"""Pipeline pós-coleta (Bloco 6.6 CP-3).

Encadeia, para uma empresa, tudo que precisa rodar depois de uma coleta para
manter os temas atualizados:

  classificação dos novos → embeddings → temas-pipeline → cruzar (literal +
  semântico) → ações N5

Roda só se houver verbatins novos significativos (≥ ``limiar``; ``--force``
ignora o limiar). "Novos" = verbatins com texto ainda **não classificados**
(``subpilar IS NULL``) — é o que a coleta deixa pendente.

Substitui o ``temas-extrair`` legado no pipeline noturno (o extrator
verbatim-a-verbatim foi expurgado no Bloco 6).
"""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from typing import Any, Dict, Optional

from src.temas.acao import gerar_e_persistir_acoes
from src.temas.cruzamento import (
    detectar_e_persistir_literais,
    detectar_e_persistir_semanticos,
)
from src.temas.embeddings import embed_verbatins_pendentes
from src.temas.pipeline import processar_empresa
import logging

logger = logging.getLogger(__name__)

# Corte #4: gate de material da cauda+warm. Default BAIXO (10) — DERIVADO do piso que
# já existe em dois lugares (tema aparece em ≥10 num bucket; Proximity de subpilar em
# ≥10), NÃO medido; a inclinação inicial era 20. Protege empresa PARADA (barra 0-9), não
# empresa ativa (≥10 acumulado roda — e a cauda já é delta-bounded por hash/incremental).
# ⚠️ Lê ESTADO (verbatins sem embedding, `contar_pendente_cauda`), NÃO os novos desta
# coleta → ACUMULA entre coletas: baixo volume NUNCA congela (ver o docstring de lá).
# Override por empresa em ``empresas.pos_coleta_limiar``.
LIMIAR_NOVOS_DEFAULT = 10
CUSTO_USD_POR_CLASSIFICACAO = 0.0005  # Haiku, estimativa

# Marcador terminal de falha de classificação (CP-fix-classificador). Gravado em
# verbatins.prompt_versao quando o classificador esgota reroll Haiku (3x) +
# escalada Sonnet. Distingue falha real de sem_lastro legítimo (prompt_versao=
# 'v3.0') sem violar o CHECK de subpilar nem poluir a auditoria. Auditável via
# WHERE prompt_versao = 'falha-classificacao'.
MARCADOR_FALHA_CLASSIFICACAO = "falha-classificacao"

# Tipos de erro de um item ``errored`` da Batch API que podem sumir sozinhos: o resgate em lote
# que falha com um deles NÃO marca falha (fica NULL, volta à fila). Espelha
# ``classifier_v3._erro_passageiro`` do caminho em série. ``None`` (tipo ilegível) também é
# passageiro: na dúvida não condena.
_ERROS_LOTE_PASSAGEIROS = frozenset(
    {"overloaded_error", "api_error", "rate_limit_error", "timeout_error", None}
)


@dataclass
class ResumoPosColeta:
    empresa_id: int
    limiar: int = LIMIAR_NOVOS_DEFAULT
    novos: int = 0
    executou: bool = False
    motivo_skip: Optional[str] = None
    classificados: int = 0
    classif_falhas: int = 0
    embeddings_gerados: int = 0
    clusters_rotulados: int = 0
    falha_sistemica: bool = False  # rotulagem caiu na rodada (LLM infra) → 0 temas ≠ realidade
    falha_sistemica_motivo: Optional[str] = None
    cruz_literais: int = 0
    cruz_semanticos: int = 0
    acoes: int = 0
    # Distribuição de símbolos pelos pilares (CP distribuicao-simbolos)
    simbolos_redistribuidos: int = 0
    # Cauda editorial (Bloco 8 / PA.5)
    anomalias: int = 0
    # leitura editorial das anomalias — só o delta (anomalias sem leitura)
    anomalias_leituras_geradas: int = 0
    anomalias_leituras_falhas: int = 0
    diagnostico_gerados: int = 0
    diagnostico_pulados: int = 0
    perspectivas_classificadas: int = 0
    sugestoes_subpilares: int = 0
    sugestoes_geradas: int = 0
    sugestoes_pulados: int = 0
    # Escopo loja (Bloco 9 / CP-A5) — agregado das lojas qualificadas (≥30)
    lojas_qualificadas: int = 0
    loja_diag_gerados: int = 0
    loja_diag_pulados: int = 0
    loja_sug_geradas: int = 0
    loja_sug_pulados: int = 0
    # Relatórios (Bloco 9 / B1'..B4) — pré-aquecem cache; skip por hash em cada seção
    relatorios_aquecidos: int = 0
    relatorios_falhas: int = 0
    relatorios_tokens_in: int = 0
    relatorios_tokens_out: int = 0
    custo_estimado_usd: float = 0.0


def contar_novos(empresa_id: int) -> int:
    """Verbatins com texto ainda não classificados (``subpilar IS NULL``)."""
    from sqlalchemy import func

    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    with db_session() as s:
        return (
            s.query(func.count(Verbatim.id))
            .filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.tem_texto.is_(True),
                Verbatim.subpilar.is_(None),
            )
            .scalar()
        )


def tamanho_reprocessamento(empresa_id: int) -> Dict[str, int]:
    """O tamanho do que o "♻️ Reprocessar" vai rodar, contado (não estimado em R$, que não
    é medido): pendentes de classificação, manifestações com texto da empresa (base dos
    temas) e lojas com diagnóstico próprio (cada uma ganha diagnóstico e sugestões)."""
    from sqlalchemy import func

    from src.diagnostico.leituras import lojas_qualificadas
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    with db_session() as s:
        com_texto = (
            s.query(func.count(Verbatim.id))
            .filter(Verbatim.empresa_id == empresa_id, Verbatim.tem_texto.is_(True))
            .scalar()
            or 0
        )
        lojas = len(lojas_qualificadas(s, empresa_id))
    return {"pendentes": contar_novos(empresa_id), "com_texto": com_texto, "lojas": lojas}


def contar_pendente_cauda(empresa_id: int) -> int:
    """Material que a CAUDA ainda não consumiu = verbatins com texto SEM embedding do
    MODELO_PADRAO. É o sinal do gate da cauda (corte #4).

    ⚠️ É um ESTOQUE lido do BANCO, não o fluxo desta coleta: a cabeça classifica sempre
    (dá subpilar), mas SÓ a cauda embeda. Uma coleta gateada (pendente < limiar) deixa
    seus verbatins classificados-sem-embedding → contam na PRÓXIMA. Então 3 dias de 5
    verbatins acumulam 15 e a cauda roda no 4º dia. **Empresa de baixo volume NÃO
    congela** — quem lê "gate de 10" tem de entender que os 10 ACUMULAM entre coletas.
    NÃO olha ``subpilar_null`` (cabeça classifica sempre → 0) nem ``desfecho_null``."""
    from sqlalchemy import func

    from src.models.temas import VerbatimEmbedding
    from src.models.verbatim import Verbatim
    from src.temas.embeddings import MODELO_PADRAO
    from src.utils.db import db_session

    with db_session() as s:
        tem_emb = s.query(VerbatimEmbedding.verbatim_id).filter(
            VerbatimEmbedding.modelo == MODELO_PADRAO
        )
        return (
            s.query(func.count(Verbatim.id))
            .filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.tem_texto.is_(True),
                ~Verbatim.id.in_(tem_emb),
            )
            .scalar()
            or 0
        )


def limiar_efetivo(empresa_id: int, limiar_param: Optional[int] = None) -> int:
    """Limiar da cauda: param explícito > coluna por-empresa > default do código."""
    if limiar_param is not None:
        return limiar_param
    from src.models.empresa import Empresa
    from src.utils.db import db_session

    with db_session() as s:
        emp = s.get(Empresa, empresa_id)
        v = getattr(emp, "pos_coleta_limiar", None) if emp else None
    return v if v is not None else LIMIAR_NOVOS_DEFAULT


def classificar_pendentes(
    empresa_id: int, limite: Optional[int] = None, chunk: int = 200
) -> Dict[str, int]:
    """Classifica os verbatins pendentes (``subpilar NULL``) — dispatcher.

    Por padrão usa o **Anthropic Message Batches API** (assíncrono, ~50% mais
    barato, sem rate-limit por minuto). Com ``ANTHROPIC_BATCH_ENABLED=false``
    cai no caminho **serial** atual (``_classificar_pendentes_serial``), idêntico
    byte-a-byte — rollback sem deploy.

    Assinatura e retorno (``{"classificados", "falhas"}``) inalterados — o
    ``ResumoPosColeta`` e o ``flask pipeline-pos-coleta`` continuam funcionando.
    """
    import os

    if os.getenv("ANTHROPIC_BATCH_ENABLED", "true").lower() == "true":
        return _classificar_pendentes_batch(empresa_id, limite=limite, chunk=chunk)
    return _classificar_pendentes_serial(empresa_id, limite=limite, chunk=chunk)


def _classificar_pendentes_serial(
    empresa_id: int, limite: Optional[int] = None, chunk: int = 200
) -> Dict[str, int]:
    """Caminho SERIAL (1 chamada ``classificar()`` por verbatim).

    Persiste ``subpilar/tipo/confianca/justificativa/prompt_versao``. Falha
    individual não aborta o lote (loga e segue).

    **Commit a cada ``chunk`` (default 200)**: se o processo morrer no meio (a
    pós-coleta roda em daemon-thread do worker), o progresso já commitado fica
    salvo e é RETOMÁVEL — re-rodar pega só os pendentes restantes (subpilar ainda
    NULL). Carrega os pendentes 1× (não re-consulta por chunk: infra-falha mantém
    NULL e um re-query daria loop infinito).
    """
    from src.classifier.classifier_v3 import classificar
    from src.jornada import jornada_da_empresa, normalizar_etapa
    from src.models.empresa import Empresa
    from src.models.fonte import Fonte
    from src.models.local import Local
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    stats = {"classificados": 0, "falhas": 0}
    with db_session() as s:
        emp = s.get(Empresa, empresa_id)
        nome = emp.nome if emp else None
        setor = emp.setor if emp else None
        fontes = {
            f.id: f.conector_tipo for f in s.query(Fonte).filter_by(empresa_id=empresa_id).all()
        }
        # CP local-no-prompt: nome do local p/ o prompt saber que reviews de loja-tenant
        # (Unidas, McDonald's…) são parte da empresa multi-tenant (não descartar sem_lastro).
        locais = {x.id: x.nome for x in s.query(Local).filter_by(empresa_id=empresa_id).all()}
        # Frente Jornada: jornada ativa 1× por rodada (rótulos p/ o prompt + versão p/ carimbo).
        # Sem jornada → etapa fica NULL (classificador não recebe lista, não força etapa).
        jornada_versao, jornada_rotulos = jornada_da_empresa(s, empresa_id)
        q = s.query(Verbatim).filter(
            Verbatim.empresa_id == empresa_id,
            Verbatim.tem_texto.is_(True),
            Verbatim.subpilar.is_(None),
        )
        if limite:
            q = q.limit(limite)
        # Lê os pendentes 1× e captura o que ``classificar`` precisa em valores
        # planos: após um ``s.commit()`` os objetos expiram; assim não recarregamos
        # (set de atributo não dispara load — só leitura dispararia).
        pend = [(v, v.texto, v.fonte_id, v.local_id) for v in q.all()]
        for i, (v, texto, fonte_id, local_id) in enumerate(pend, 1):
            try:
                r = classificar(
                    texto=texto,
                    empresa_nome=nome,
                    empresa_setor=setor,
                    fonte_tipo=fontes.get(fonte_id),
                    local_nome=locais.get(local_id),
                    etapas=jornada_rotulos or None,
                )
                v.subpilar = r.subpilar
                v.tipo = r.tipo
                v.confianca = r.confianca
                v.justificativa = r.justificativa
                v.prompt_versao = r.prompt_versao
                # Frente Jornada: grava a etapa CRUA validada contra a jornada + a confiança
                # própria dela; carimba a versão (lazy). O knob de confiança é na LEITURA.
                if jornada_rotulos:
                    etapa_val = normalizar_etapa(r.etapa, jornada_rotulos)
                    v.etapa = etapa_val
                    v.etapa_confianca = r.etapa_confianca if etapa_val else None
                    v.etapa_versao = jornada_versao if etapa_val else None
                stats["classificados"] += 1
            except ValueError as exc:
                # Falha TERMINAL: reroll Haiku (3x) + escalada Sonnet esgotados
                # (ou restrição violada) — o conteúdo é inclassificável
                # (ambíguo/sem âncora). Grava marcador em vez de NULL: sai da
                # fila (subpilar != NULL) e não reprocessa a cada rodada (custo
                # LLM invisível). O flag em prompt_versao distingue de sem_lastro
                # legítimo (v3.0); subpilar=sem_lastro/tipo=inativo respeita o
                # CHECK e fica fora do ratio/Proximity.
                v.subpilar = "sem_lastro"
                v.tipo = "inativo"
                v.confianca = 0.0
                v.prompt_versao = MARCADOR_FALHA_CLASSIFICACAO
                stats["falhas"] += 1
                logger.warning(
                    f"[pos-coleta] verbatim={v.id} MARCADO "
                    f"{MARCADOR_FALHA_CLASSIFICACAO} (terminal, fora da fila) "
                    f"após reroll+Sonnet: {exc}"
                )
            except Exception as exc:  # noqa: BLE001
                # Falha de INFRA (rede/API; RuntimeError de retry 429/5xx
                # esgotado): NÃO é terminal — pode ser transitória. Mantém
                # subpilar=NULL para o verbatim reentrar na fila e ser
                # reprocessado numa próxima rodada (não marca como falha um
                # verbatim classificável só porque a rede caiu).
                logger.warning(
                    f"[pos-coleta] verbatim={v.id} falha NÃO-terminal "
                    f"(mantido na fila): {type(exc).__name__}: {exc}"
                )
                stats["falhas"] += 1
            # Commit a cada ``chunk`` → progresso parcial durável e retomável.
            if i % chunk == 0:
                s.commit()
    return stats


# ── Caminho BATCH (Anthropic Message Batches API) ─────────────────────────


def _batch_knobs() -> Dict[str, int]:
    """Lê os knobs do batch de env (no momento da chamada → testável)."""
    import os

    return {
        "poll_s": int(os.getenv("ANTHROPIC_BATCH_POLL_SECONDS", "30")),
        "timeout_s": int(os.getenv("ANTHROPIC_BATCH_TIMEOUT_MIN", "120")) * 60,
        "max_requests": int(os.getenv("ANTHROPIC_BATCH_MAX_REQUESTS", "10000")),
        "pass2_serial_max": int(os.getenv("ANTHROPIC_BATCH_PASS2_SERIAL_MAX", "50")),
    }


# Namespace fixo dos advisory locks de pós-coleta (evita colisão com outros locks).
_LOCK_NS = 0x504F  # 'PO' — Pós-cOleta


@contextmanager
def _lock_empresa(empresa_id: int):
    """Lock por-empresa pra serializar a classificação em batch entre PROCESSOS
    (anti-duplo-submit concorrente — duas execuções simultâneas da mesma empresa).

    Postgres: ``pg_try_advisory_lock`` (não-bloqueante) numa conexão dedicada,
    liberado no fim do bloco (ou na morte do processo → conexão fecha). Outros
    dialetos (SQLite/testes): no-op, sempre adquire.

    Yields:
        ``True`` se adquiriu o lock (pode prosseguir); ``False`` se outro processo
        já está classificando esta empresa (o caller deve pular).
    """
    from sqlalchemy import text

    from src.utils.db import get_engine

    engine = get_engine()
    if engine.dialect.name != "postgresql":
        yield True
        return
    conn = engine.connect()
    got = False
    try:
        got = bool(
            conn.execute(
                text("SELECT pg_try_advisory_lock(:ns, :eid)"),
                {"ns": _LOCK_NS, "eid": int(empresa_id)},
            ).scalar()
        )
        conn.commit()
        yield got
    finally:
        try:
            if got:
                conn.execute(
                    text("SELECT pg_advisory_unlock(:ns, :eid)"),
                    {"ns": _LOCK_NS, "eid": int(empresa_id)},
                )
                conn.commit()
        finally:
            conn.close()


def _refazer_leituras_desatualizadas(empresa_id: int, od) -> Dict[str, int]:
    """Refaz SÓ as leituras de diagnóstico que já existem e divergem do dado vivo, no escopo
    empresa e em cada loja qualificada (os escopos que a cauda gera). Leitura stale trava o
    impresso (``relatorios/gates.bloquear_se_stale``); sem isto, o comentário que a cabeça
    classifica deixa o PDF travado até a próxima cauda. Escopo sem leitura fica para a cauda
    (a primeira geração é dela). Custo no odômetro, na mesma etiqueta da cauda."""
    from src.diagnostico.leituras import (
        gerar_e_persistir_diagnostico,
        lojas_qualificadas,
        subpilares_stale,
    )
    from src.utils.db import db_session

    with db_session() as s:
        alvos = {
            lid: subpilares_stale(s, empresa_id, None, lid)
            for lid in [None] + list(lojas_qualificadas(s, empresa_id))
        }
    m = {"empresa": 0, "loja": 0}
    for lid, subs in alvos.items():
        if not subs:
            continue
        md = gerar_e_persistir_diagnostico(
            empresa_id, None, skip_unchanged=True, local_id=lid, subpilares=set(subs)
        )
        m["empresa" if lid is None else "loja"] += md["gerados"]
        etiqueta = "leituras_diagnosticas" if lid is None else "leituras_diagnosticas_loja"
        od.medido(etiqueta, md["in"], md["out"])
    return m


def _marcar_pos_coleta_status(empresa_id, status, pendencias=None, *, agora=None, motivo=None):
    """Persiste o estado do pós-coleta na empresa (p/ o watchdog + banner admin).

    ``rodando`` grava ``iniciado_em``; ``completo``/``interrompido``/``falha_sistemica``
    gravam ``concluido_em``. ``motivo`` (falha_sistemica) vai no snapshot de pendências
    (`falha_sistemica_motivo`), sem coluna nova. Sempre atualiza o snapshot. Best-effort:
    nunca derruba o pós-coleta se a escrita de status falhar."""
    import json as _json
    from datetime import datetime as _dt

    from src.models.empresa import Empresa
    from src.utils.db import db_session

    agora = agora or _dt.utcnow()
    try:
        with db_session() as s:
            emp = s.get(Empresa, empresa_id)
            if emp is None:
                return
            emp.pos_coleta_status = status
            pend = dict(pendencias) if pendencias is not None else None
            if motivo is not None:
                pend = pend or {}
                pend["falha_sistemica_motivo"] = motivo
            if pend is not None:
                emp.pos_coleta_pendencias_json = _json.dumps(pend, ensure_ascii=False)
            if status == "rodando":
                emp.pos_coleta_iniciado_em = agora
            elif status in ("completo", "interrompido", "falha_sistemica"):
                emp.pos_coleta_concluido_em = agora
    except Exception as exc:  # status é observabilidade, não pode quebrar o pipeline
        logger.warning(f"[pos-coleta-status] empresa {empresa_id}: {type(exc).__name__}: {exc}")


def _carregar_contexto(s, empresa_id: int) -> Dict[str, Any]:
    """Contexto de classificação (nome/setor + mapas fonte→tipo e local→nome)."""
    from src.jornada import jornada_da_empresa
    from src.models.empresa import Empresa
    from src.models.fonte import Fonte
    from src.models.local import Local

    emp = s.get(Empresa, empresa_id)
    # Frente Jornada: rótulos p/ INJETAR no prompt (montar_params/classificar). A ESCRITA
    # da etapa é self-contained em _aplicar_resultado (via a sessão do verbatim), então
    # não precisa threadar ctx pelos 5 pontos de escrita do batch.
    jornada_versao, jornada_rotulos = jornada_da_empresa(s, empresa_id)
    return {
        "nome": emp.nome if emp else None,
        "setor": emp.setor if emp else None,
        "fontes": {f.id: f.conector_tipo for f in s.query(Fonte).filter_by(empresa_id=empresa_id)},
        "locais": {x.id: x.nome for x in s.query(Local).filter_by(empresa_id=empresa_id)},
        "jornada_versao": jornada_versao,
        "jornada_rotulos": jornada_rotulos,
    }


def _aplicar_resultado(v, r) -> None:
    """Grava um ``ResultadoClassificacao`` no verbatim."""
    v.subpilar = r.subpilar
    v.tipo = r.tipo
    v.confianca = r.confianca
    v.justificativa = r.justificativa
    v.prompt_versao = r.prompt_versao
    _aplicar_etapa(v, r)


def _aplicar_etapa(v, r) -> None:
    """Frente Jornada: grava a etapa CRUA validada contra a jornada da empresa + carimba a
    versão. Self-contained: busca a jornada pela sessão do próprio verbatim (cache em
    ``session.info``, 1× por empresa por sessão) — cobre os 5 pontos de escrita do batch
    sem threadar ctx. Sem jornada configurada → não escreve nada (etapa fica NULL)."""
    from sqlalchemy.orm import object_session

    from src.jornada import jornada_da_empresa, normalizar_etapa

    s = object_session(v)
    if s is None:
        return
    cache = s.info.setdefault("_jornada_cache", {})
    if v.empresa_id not in cache:
        cache[v.empresa_id] = jornada_da_empresa(s, v.empresa_id)
    versao, rotulos = cache[v.empresa_id]
    if not rotulos:
        return
    etapa_val = normalizar_etapa(getattr(r, "etapa", None), rotulos)
    v.etapa = etapa_val
    v.etapa_confianca = getattr(r, "etapa_confianca", None) if etapa_val else None
    v.etapa_versao = versao if etapa_val else None


def _marcar_terminal(v) -> None:
    """Marca o verbatim como falha terminal (mesmo padrão do caminho serial)."""
    v.subpilar = "sem_lastro"
    v.tipo = "inativo"
    v.confianca = 0.0
    v.prompt_versao = MARCADOR_FALHA_CLASSIFICACAO


def _texto_hash(texto: str) -> str:
    import hashlib

    from src.classifier.classifier_v3 import MAX_TEXTO_CHARS

    return hashlib.sha1(texto[:MAX_TEXTO_CHARS].encode("utf-8")).hexdigest()[:16]


def _marcar_batch_status(empresa_id: int, batch_id: str, status: str) -> None:
    from src.models.classificacao_batch import ClassificacaoBatch
    from src.utils.db import db_session

    with db_session() as s:
        row = (
            s.query(ClassificacaoBatch).filter_by(empresa_id=empresa_id, batch_id=batch_id).first()
        )
        if row is not None:
            row.status = status


def _submeter_batch(client, items, modelo: str, empresa_id: int, passe: int, ctx) -> str:
    """Monta+submete um batch e PERSISTE o batch_id (status=submitted) antes de esperar.

    ``items``: lista de ``(vid, texto, fonte_id, local_id)``.
    """
    from src.classifier.classifier_v3 import montar_params_classificacao
    from src.models.classificacao_batch import ClassificacaoBatch
    from src.utils.db import db_session

    requests = [
        {
            "custom_id": str(vid),
            "params": montar_params_classificacao(
                texto,
                modelo,
                empresa_nome=ctx["nome"],
                empresa_setor=ctx["setor"],
                fonte_tipo=ctx["fontes"].get(fonte_id),
                local_nome=ctx["locais"].get(local_id),
                etapas=ctx.get("jornada_rotulos") or None,
            ),
        }
        for (vid, texto, fonte_id, local_id) in items
    ]
    batch = client.messages.batches.create(requests=requests)
    with db_session() as s:
        s.add(
            ClassificacaoBatch(empresa_id=empresa_id, batch_id=batch.id, modelo=modelo, passe=passe)
        )
    return batch.id


def _poll_batch(client, batch_id: str, knobs) -> bool:
    """Faz polling até ``processing_status='ended'``. ``True``=ended, ``False``=timeout."""
    import time

    waited = 0
    while True:
        b = client.messages.batches.retrieve(batch_id)
        if getattr(b, "processing_status", None) == "ended":
            return True
        if waited >= knobs["timeout_s"]:
            return False
        time.sleep(knobs["poll_s"])
        waited += knobs["poll_s"]


def _split(seq, n):
    passo = max(1, n)
    for i in range(0, len(seq), passo):
        fim = i + passo
        yield seq[i:fim]


def _consumir_passe1(client, batch_id, empresa_id, stats, passe2, ctx, chunk) -> None:
    """Lê os resultados do batch Haiku e aplica a classificação.

    succeeded+parseável+confiança ok → salva. succeeded+baixa-confiança →
    Passe 2 (escalada, retém o resultado Haiku). succeeded-mas-inválido →
    Passe 2 (reroll). errored → Passe 2 (retry). expired/canceled/ausente →
    deixa NULL (re-run reprocessa).
    """
    from src.classifier.classifier_v3 import (
        HAIKU_MODEL,
        _calcular_custo,
        _obter_gasto_mensal_sonnet,
        _parse_response,
        _registrar_metrica,
    )
    from src.config import get_config
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    config = get_config()
    threshold = float(getattr(config, "CLASSIFIER_ESCALATION_THRESHOLD", 0.6))
    escalada_on = bool(getattr(config, "CLASSIFIER_ESCALATION_ENABLED", True))
    budget = float(getattr(config, "CLASSIFIER_MONTHLY_BUDGET_USD", 50.0))
    sem_orcamento = _obter_gasto_mensal_sonnet() >= budget  # passe 1 não gasta Sonnet → 1x

    with db_session() as s:
        n = 0
        for entry in client.messages.batches.results(batch_id):
            try:
                vid = int(entry.custom_id)
            except (TypeError, ValueError):
                continue
            v = s.get(Verbatim, vid)
            if v is None or v.subpilar is not None:
                continue  # idempotente: já classificado / sumiu
            rtype = entry.result.type
            base = {"vid": vid, "texto": v.texto, "fonte_id": v.fonte_id, "local_id": v.local_id}
            if rtype == "succeeded":
                msg = entry.result.message
                custo = _calcular_custo(getattr(msg, "usage", None), HAIKU_MODEL, batch=True)
                try:
                    r = _parse_response(msg.content[0].text.strip(), modelo=HAIKU_MODEL)
                except ValueError:
                    passe2.append({**base, "motivo": "reroll", "haiku": None})
                    continue
                _registrar_metrica(
                    HAIKU_MODEL, r.prompt_versao, r, False, None, custo, 0, _texto_hash(v.texto)
                )
                if (not escalada_on) or r.confianca >= threshold or sem_orcamento:
                    _aplicar_resultado(v, r)
                    stats["classificados"] += 1
                else:
                    passe2.append({**base, "motivo": "escalation", "haiku": r})
            elif rtype == "errored":
                passe2.append({**base, "motivo": "errored", "haiku": None})
            else:
                continue  # expired / canceled → NULL p/ retry
            n += 1
            if n % chunk == 0:
                s.commit()


def _processar_passe2(client, empresa_id, passe2, stats, knobs, ctx, chunk) -> None:
    """Roteia o Passe 2: serial via ``classificar()`` (fila pequena) ou batch Sonnet."""
    if len(passe2) <= knobs["pass2_serial_max"]:
        _passe2_serial(empresa_id, passe2, stats, ctx, chunk)
    else:
        _passe2_batch_sonnet(client, empresa_id, passe2, stats, knobs, ctx, chunk)


def _passe2_serial(empresa_id, passe2, stats, ctx, chunk) -> None:
    """Fila pequena → ``classificar()`` por item (reusa reroll+escalada+orçamento+métrica)."""
    from src.classifier.classifier_v3 import classificar
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    with db_session() as s:
        for i, it in enumerate(passe2, 1):
            v = s.get(Verbatim, it["vid"])
            if v is None or v.subpilar is not None:
                continue
            try:
                r = classificar(
                    texto=it["texto"],
                    empresa_nome=ctx["nome"],
                    empresa_setor=ctx["setor"],
                    fonte_tipo=ctx["fontes"].get(it["fonte_id"]),
                    local_nome=ctx["locais"].get(it["local_id"]),
                    etapas=ctx.get("jornada_rotulos") or None,
                )
                _aplicar_resultado(v, r)
                stats["classificados"] += 1
            except ValueError as exc:
                _marcar_terminal(v)
                stats["falhas"] += 1
                logger.warning(
                    f"[pos-coleta] verbatim={v.id} MARCADO {MARCADOR_FALHA_CLASSIFICACAO}: {exc}"
                )
            except Exception as exc:  # noqa: BLE001
                logger.warning(
                    f"[pos-coleta] verbatim={v.id} falha NÃO-terminal "
                    f"(mantido na fila): {type(exc).__name__}: {exc}"
                )
                stats["falhas"] += 1
            if i % chunk == 0:
                s.commit()


def _passe2_batch_sonnet(client, empresa_id, passe2, stats, knobs, ctx, chunk) -> None:
    """Fila grande → batch Sonnet (orçamento-gated). Sem orçamento → sem Sonnet."""
    from src.classifier.classifier_v3 import _obter_gasto_mensal_sonnet, modelo_sonnet
    from src.config import get_config

    config = get_config()
    budget = float(getattr(config, "CLASSIFIER_MONTHLY_BUDGET_USD", 50.0))
    escalada_on = bool(getattr(config, "CLASSIFIER_ESCALATION_ENABLED", True))
    sonnet = modelo_sonnet()

    sem_orcamento = _obter_gasto_mensal_sonnet() >= budget
    if (not escalada_on) or sem_orcamento:
        # por_teto: escalada LIGADA mas o teto de custo mensal estourou (≠ kill-switch
        # off). Só esse caso registra "parse_fallback_budget_estourado" no reroll-item —
        # espelha o dry-run (_fallback_parse_sonnet), onde kill-switch off não gera
        # métrica de parse_fallback (apenas levanta "escalada desligada").
        _passe2_sem_sonnet(empresa_id, passe2, stats, chunk, por_teto=escalada_on and sem_orcamento)
        return

    retidos = {it["vid"]: it for it in passe2}
    for grupo in _split(passe2, knobs["max_requests"]):
        items = [(it["vid"], it["texto"], it["fonte_id"], it["local_id"]) for it in grupo]
        batch_id = _submeter_batch(client, items, sonnet, empresa_id, 2, ctx)
        if not _poll_batch(client, batch_id, knobs):
            _marcar_batch_status(empresa_id, batch_id, "timeout")
            logger.warning(f"[pos-coleta] batch Sonnet {batch_id} timeout — NULL p/ retry")
            return
        _consumir_passe2_sonnet(client, batch_id, empresa_id, stats, chunk, retidos, sonnet)
        _marcar_batch_status(empresa_id, batch_id, "processed")


def _passe2_sem_sonnet(empresa_id, passe2, stats, chunk, por_teto: bool = False) -> None:
    """Sem orçamento Sonnet: escalada mantém Haiku retido; reroll/errored vira terminal.

    ``por_teto``: True quando a escalada está ligada mas o teto de custo mensal
    estourou (≠ kill-switch off). Só nesse caso o reroll-item que vira terminal
    registra ``parse_fallback_budget_estourado`` — espelhando o dry-run, onde o
    kill-switch off não gera métrica de parse_fallback.
    """
    from src.classifier.classifier_v3 import (
        HAIKU_MODEL,
        PROMPT_VERSAO,
        _registrar_metrica,
    )
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    with db_session() as s:
        for i, it in enumerate(passe2, 1):
            v = s.get(Verbatim, it["vid"])
            if v is None or v.subpilar is not None:
                continue
            if it.get("haiku") is not None:
                _aplicar_resultado(v, it["haiku"])  # baixa-conf, orçamento estourado → fica Haiku
                stats["classificados"] += 1
            else:
                # reroll-item (subpilar inválido no passe 1) que não escalou por teto:
                # registra o motivo distinto antes do terminal (fidelidade de métrica).
                if por_teto and it.get("motivo") == "reroll":
                    _registrar_metrica(
                        HAIKU_MODEL,
                        PROMPT_VERSAO,
                        None,
                        False,
                        "parse_fallback_budget_estourado",
                        0.0,
                        0,
                        _texto_hash(it["texto"]),
                    )
                _marcar_terminal(v)
                stats["falhas"] += 1
            if i % chunk == 0:
                s.commit()


def _consumir_passe2_sonnet(client, batch_id, empresa_id, stats, chunk, retidos, modelo) -> None:
    """Lê resultados do batch Sonnet. succeeded+parse→salva(escalado); parse-fail→terminal;
    errored→mantém Haiku retido se houver, senão NULL."""
    from src.classifier.classifier_v3 import (
        PROMPT_VERSAO,
        _calcular_custo,
        _parse_response,
        _registrar_metrica,
    )
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    with db_session() as s:
        n = 0
        for entry in client.messages.batches.results(batch_id):
            try:
                vid = int(entry.custom_id)
            except (TypeError, ValueError):
                continue
            v = s.get(Verbatim, vid)
            if v is None or v.subpilar is not None:
                continue
            # motivo do item no passe 2: "reroll" (subpilar inválido no passe 1) vs
            # "escalation" (baixa confiança). Distingue a métrica da escalada Sonnet —
            # senão um reroll polui o sinal de "confianca_baixa".
            ret = retidos.get(vid)
            eh_reroll = bool(ret) and ret.get("motivo") == "reroll"
            rtype = entry.result.type
            if rtype == "succeeded":
                msg = entry.result.message
                custo = _calcular_custo(getattr(msg, "usage", None), modelo, batch=True)
                try:
                    r = _parse_response(msg.content[0].text.strip(), modelo=modelo)
                except ValueError:
                    # Sonnet também devolveu inválido. Para reroll-item, espelha o
                    # dry-run: registra o motivo distinto antes de marcar terminal.
                    if eh_reroll:
                        _registrar_metrica(
                            modelo,
                            PROMPT_VERSAO,
                            None,
                            True,
                            "parse_fallback_sonnet_invalido",
                            0.0,
                            0,
                            _texto_hash(v.texto),
                        )
                    _marcar_terminal(v)
                    stats["falhas"] += 1
                    n += 1
                    if n % chunk == 0:
                        s.commit()
                    continue
                r.escalado = True
                _registrar_metrica(
                    modelo,
                    r.prompt_versao,
                    r,
                    True,
                    "parse_fallback" if eh_reroll else "confianca_baixa",
                    custo,
                    0,
                    _texto_hash(v.texto),
                )
                _aplicar_resultado(v, r)
                stats["classificados"] += 1
            else:
                # errored/expired/canceled: nunca em silêncio (log ERROR com tag fixa). Se era
                # escalada (temos Haiku retido), fica Haiku. Se era resgate (reroll), a mesma
                # regra do caminho em série: ``errored`` PERMANENTE (ex.: 404 de modelo
                # aposentado) marca falha; ``errored`` PASSAGEIRO (sobrecarga, 5xx, 429) e
                # expired/canceled seguem NULL p/ retry — sobrecarga não condena de vez.
                ret = retidos.get(vid)
                haiku = ret.get("haiku") if ret else None
                erro = getattr(entry.result, "error", None)
                tipo_erro = getattr(getattr(erro, "error", None), "type", None)
                logger.error(
                    f"[pos-coleta] ESCALADA SONNET FALHOU (lote {batch_id}) verbatim={vid} "
                    f"motivo={'reroll' if eh_reroll else 'escalation'} modelo={modelo} "
                    f"resultado={rtype} tipo={tipo_erro}: {str(erro)[:200]}"
                )
                if haiku is not None:
                    _aplicar_resultado(v, haiku)
                    stats["classificados"] += 1
                elif eh_reroll and rtype == "errored" and tipo_erro not in _ERROS_LOTE_PASSAGEIROS:
                    _marcar_terminal(v)
                    stats["falhas"] += 1
                else:
                    continue
            n += 1
            if n % chunk == 0:
                s.commit()


def _reatar_batches_abertos(client, empresa_id, stats, ctx, knobs, chunk) -> bool:
    """Reata batches abertos (status ``submitted``/``timeout``) ANTES de submeter
    novos — guard anti-duplo-submit.

    Se há batch aberto, **AGUARDA** ele terminar (poll até ``ended``) e consome —
    em vez de pular e ressubmeter os mesmos verbatins (que seguem ``subpilar NULL``
    até o consumo, então reentrariam na fila e gerariam um batch duplicado, pago
    em dobro). Cobre também o batch que deu ``timeout`` na submissão original
    (status reentrante). Passe 1 reatado roda seu próprio Passe 2.

    Returns:
        ``True`` se TODOS os abertos foram drenados (consumidos) → seguro submeter
        novos. ``False`` se algum não terminou (poll-timeout) ou falhou ao reatar
        → o caller **NÃO** deve submeter novos.
    """
    from src.models.classificacao_batch import ClassificacaoBatch
    from src.utils.db import db_session

    with db_session() as s:
        abertos = [
            (r.batch_id, r.passe, r.modelo)
            for r in s.query(ClassificacaoBatch).filter(
                ClassificacaoBatch.empresa_id == empresa_id,
                ClassificacaoBatch.status.in_(("submitted", "timeout")),
            )
        ]
    for batch_id, passe, modelo in abertos:
        try:
            b = client.messages.batches.retrieve(batch_id)
            if getattr(b, "processing_status", None) != "ended":
                # AGUARDA terminar (anti-duplo-submit) — não pula nem ressubmete.
                if not _poll_batch(client, batch_id, knobs):
                    logger.warning(
                        f"[pos-coleta] batch aberto {batch_id} ainda processando "
                        f"(poll-timeout) — NÃO submete novos (anti-duplo-submit)"
                    )
                    return False
            if passe == 1:
                passe2: list = []
                _consumir_passe1(client, batch_id, empresa_id, stats, passe2, ctx, chunk)
                if passe2:
                    _processar_passe2(client, empresa_id, passe2, stats, knobs, ctx, chunk)
            else:
                _consumir_passe2_sonnet(client, batch_id, empresa_id, stats, chunk, {}, modelo)
            _marcar_batch_status(empresa_id, batch_id, "processed")
        except Exception as exc:  # noqa: BLE001
            logger.warning(
                f"[pos-coleta] reatamento do batch {batch_id} falhou: "
                f"{type(exc).__name__}: {exc} — NÃO submete novos"
            )
            return False
    return True


def _classificar_pendentes_batch(
    empresa_id: int, limite: Optional[int] = None, chunk: int = 200
) -> Dict[str, int]:
    """Classifica os pendentes via Anthropic Message Batches API (2 passes).

    Passe 1 = batch Haiku sobre todos os pendentes. Passe 2 (errored +
    não-parseáveis + baixa-confiança) = serial via ``classificar()`` (fila
    pequena) ou batch Sonnet (fila grande). Reata batches em aberto antes de
    submeter. Timeout persiste o batch_id e sai deixando NULL p/ retry.
    """
    from src.classifier.classifier_v3 import HAIKU_MODEL, _get_client
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    stats = {"classificados": 0, "falhas": 0}
    knobs = _batch_knobs()
    client = _get_client()

    # Lock por-empresa: serializa execuções concorrentes (anti-duplo-submit). Se
    # outro processo já está classificando esta empresa, pula sem submeter nada.
    with _lock_empresa(empresa_id) as got_lock:
        if not got_lock:
            logger.info(
                f"[pos-coleta] empresa {empresa_id}: outra execução já está "
                f"classificando (lock) — pulando (anti-duplo-submit concorrente)"
            )
            return stats

        with db_session() as s:
            ctx = _carregar_contexto(s, empresa_id)

        # 1. Reata/aguarda batches abertos (morte de processo anterior). Se NÃO
        #    drenou tudo (poll-timeout/erro), NÃO submete novos — os verbatins do
        #    batch aberto seguem NULL e seriam ressubmetidos = duplo-submit.
        if not _reatar_batches_abertos(client, empresa_id, stats, ctx, knobs, chunk):
            return stats

        # 2. Carrega pendentes (após o reatamento, que pode ter classificado parte).
        with db_session() as s:
            q = s.query(Verbatim).filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.tem_texto.is_(True),
                Verbatim.subpilar.is_(None),
            )
            if limite:
                q = q.limit(limite)
            pend = [(v.id, v.texto, v.fonte_id, v.local_id) for v in q.all()]

        if not pend:
            return stats

        # 3. Passe 1 — batch Haiku (split por ANTHROPIC_BATCH_MAX_REQUESTS).
        passe2: list = []
        for grupo in _split(pend, knobs["max_requests"]):
            try:
                batch_id = _submeter_batch(client, grupo, HAIKU_MODEL, empresa_id, 1, ctx)
                if not _poll_batch(client, batch_id, knobs):
                    _marcar_batch_status(empresa_id, batch_id, "timeout")
                    logger.warning(
                        f"[pos-coleta] batch Haiku {batch_id} timeout "
                        f"({knobs['timeout_s']}s) — batch_id persistido, NULL p/ retry"
                    )
                    return stats
                _consumir_passe1(client, batch_id, empresa_id, stats, passe2, ctx, chunk)
                _marcar_batch_status(empresa_id, batch_id, "processed")
            except Exception as exc:  # noqa: BLE001
                logger.warning(
                    f"[pos-coleta] batch Haiku falhou: {type(exc).__name__}: {exc} — NULL p/ retry"
                )
                return stats

        # 4. Passe 2 — escalada/reroll.
        if passe2:
            _processar_passe2(client, empresa_id, passe2, stats, knobs, ctx, chunk)

        return stats


def _classificar_casos_ra(empresa_id: int) -> Dict[str, int]:
    """F3.1: classifica o DESFECHO dos casos ReclameAqui da empresa (só
    ``desfecho IS NULL`` — casos novos ou de thread mudada). Determinístico p/ os
    claros; Sonnet só p/ o ambíguo. $0 quando a empresa não tem fonte/caso RA
    pendente. Devolve tokens agregados (in/out) p/ o custo do pós-coleta."""
    from src.coletor.caso_classificador import gerar_desfecho_pendentes
    from src.models.fonte import Fonte
    from src.utils.db import db_session

    tin = tout = 0
    with db_session() as s:
        ra_fontes = [
            fid
            for (fid,) in s.query(Fonte.id).filter_by(
                empresa_id=empresa_id, conector_tipo="reclame_aqui"
            )
        ]
    for fid in ra_fontes:
        try:
            d = gerar_desfecho_pendentes(fid)
        except Exception as exc:  # não aborta o pós-coleta (temas/diagnóstico já feitos)
            logger.warning(
                f"[pos_coleta] desfecho RA fonte {fid} falhou: {type(exc).__name__}: {exc}"
            )
            continue
        tin += d["in"]
        tout += d["out"]
    return {"in": tin, "out": tout}


def executar_pos_coleta(
    empresa_id: int,
    *,
    limiar: Optional[int] = None,
    force: bool = False,
    limite: Optional[int] = None,
    callback_progresso: Optional[Any] = None,
    aplicar_janela: bool = True,
) -> ResumoPosColeta:
    """Orquestra o pós-coleta em CABEÇA (sempre) + CAUDA (gateada) — corte #4.

    CABEÇA (barata, bounded pelo que entrou): classifica verbatins novos + desfecho RA
    dos casos novos. Roda SEMPRE — o dado novo nunca fica sem classificar.
    CAUDA (cara/all-time/superlinear): embeddings → temas → cruzamentos → ações →
    ratios → anomalias → editorial. Só roda se ``pendente_cauda ≥ limiar`` OU ``force``.
    ``limiar=None`` → ``limiar_efetivo`` (coluna por-empresa ou default). ``pendente_cauda``
    = verbatins com texto SEM embedding (o material que a cauda ainda não consumiu).

    ``limite`` (opcional) cap o número de verbatins pendentes **classificados**
    nesta execução (repassado a ``classificar_pendentes``). As etapas seguintes
    (embeddings, temas, cruzamentos…) seguem operando sobre a empresa inteira —
    o cap vale só para a classificação.

    ``aplicar_janela`` (default ``True``) repassa a janela temporal ao
    ``processar_empresa``: na coleta normal só re-clusteriza buckets recentes
    (barato). Para um reprocesso **retroativo** (reconciliação pós-reclassificação
    de dados antigos), passe ``False`` — só assim o cache de TODOS os buckets é
    regenerado; senão buckets fora da janela ficam com volume defasado.
    """
    from src.temas.watchdog import pendencias_pos_coleta

    lim = limiar_efetivo(empresa_id, limiar)
    r = ResumoPosColeta(empresa_id=empresa_id, limiar=lim)
    r.novos = contar_novos(empresa_id)  # o que entrou (relatório)
    _marcar_pos_coleta_status(empresa_id, "rodando", pendencias_pos_coleta(empresa_id))

    # ── CABEÇA (SEMPRE) — processa o dado novo; barata, bounded pelo que entrou ──
    # Vínculo de tema que nasceu antes da classificação guarda bucket "None"; os que estavam
    # sem classificação agora são re-sincronizados depois dela (src/temas/vinculos.py).
    from src.temas.vinculos import ids_sem_classificacao, sincronizar_bucket_vinculos
    from src.utils.db import db_session

    _sem_classif = ids_sem_classificacao(empresa_id)
    cs = classificar_pendentes(empresa_id, limite=limite)
    with db_session() as _s:
        _n_sync = sincronizar_bucket_vinculos(_s, _sem_classif)
    if _n_sync:
        logger.info(
            f"[pos-coleta] empresa={empresa_id} vínculos de tema re-sincronizados: {_n_sync}"
        )
    r.classificados = cs["classificados"]
    r.classif_falhas = cs["falhas"]
    # desfecho RA dos casos novos (era o passo 14) — sobe pra cabeça. Só ambíguo custa
    # Sonnet; determinístico = $0. Rodando sempre, ``desfecho_null`` nunca acumula.
    _casos_ra = _classificar_casos_ra(empresa_id)
    # Odômetro: cada parte do custo com a sua natureza (medido pela API × estimado por item),
    # gravado em ``custos_execucao`` ao fim — antes era somado aqui e descartado pelos
    # caminhos automáticos.
    from src.custos.odometro import Odometro

    od = Odometro()
    od.estimado(
        "classificacao",
        r.classificados * CUSTO_USD_POR_CLASSIFICACAO,
        f"{r.classificados} classificados × US$ {CUSTO_USD_POR_CLASSIFICACAO} (conta fixa)",
    )
    od.medido("desfecho_ra", _casos_ra["in"], _casos_ra["out"])

    # ── GATE DA CAUDA — só o caro. Não olha subpilar_null/desfecho_null (na cabeça) ──
    pendente = contar_pendente_cauda(empresa_id)
    if not force and pendente < lim:
        # A cabeça mudou contagens: a leitura de diagnóstico de cada posição atingida fica
        # desatualizada e TRAVA o impresso até a cauda rodar (dias, com poucos novos/dia).
        # Refaz aqui só as leituras que já existem e divergem — nunca a primeira geração.
        mr = _refazer_leituras_desatualizadas(empresa_id, od)
        r.diagnostico_gerados, r.loja_diag_gerados = mr["empresa"], mr["loja"]
        r.motivo_skip = f"cauda pulada (pendente {pendente} < {lim}) — cabeça processou o novo"
        r.custo_estimado_usd = round(od.total, 4)
        od.gravar(empresa_id, "pos_coleta", cauda_executou=False)
        _marcar_pos_coleta_status(empresa_id, "completo", pendencias_pos_coleta(empresa_id))
        return r

    r.executou = True  # a cauda rodou
    emb = embed_verbatins_pendentes(empresa_id)
    r.embeddings_gerados = int(emb.get("gerados", 0))
    # Mesma estimativa do callback de embeddings.py: ~50 tokens/verbatim × US$ 0,02/1M.
    od.estimado(
        "embeddings",
        r.embeddings_gerados * 50 / 1e6 * 0.02,
        f"{r.embeddings_gerados} verbatins × ~50 tokens × US$ 0,02/1M (estimativa)",
    )

    rp = processar_empresa(
        empresa_id, callback_progresso=callback_progresso, aplicar_janela=aplicar_janela
    )
    r.clusters_rotulados = rp.clusters_rotulados
    r.falha_sistemica = rp.falha_sistemica
    r.falha_sistemica_motivo = rp.falha_sistemica_motivo

    if rp.catalogo:
        # Catálogo de rupturas: cada linha mora numa posição só, então não há cruzamento; as
        # ações de venda nasciam dele e do nome do tema agrupado — voltam no pedaço dos planos.
        from types import SimpleNamespace

        rsem = ra = SimpleNamespace(input_tokens=0, output_tokens=0)
    else:
        rl = detectar_e_persistir_literais(empresa_id)
        r.cruz_literais = rl.cruzamentos_criados

        rsem = detectar_e_persistir_semanticos(empresa_id)
        r.cruz_semanticos = rsem.cruzamentos_criados

        ra = gerar_e_persistir_acoes(empresa_id)
        r.acoes = ra.acoes_geradas

    # ── Distribuição de símbolos pelos pilares (CP distribuicao-simbolos) ──
    # ANTES da camada quantitativa (ratios_mensais ↓ e tudo que lê subpilar):
    # redistribui TODOS os símbolos (tem_texto=False) pela proporção de pilares
    # dos textos da MESMA valência, cascata loja→agrup→empresa→igual. Roda após a
    # classificação de texto (proporção final) e $0 (sem LLM). Determinístico.
    from src.coletor.distribuicao_simbolos import redistribuir_simbolos

    r.simbolos_redistribuidos = redistribuir_simbolos(empresa_id)["total_simbolos"]

    # ── Cauda editorial (Bloco 8 / PA.5) — estado coerente após cada coleta ──
    # anomalias ($0): recomputa série + detecta (preserva validação humana).
    from src.anomalias.combinador import detectar_e_persistir
    from src.anomalias.ratios import recomputar_ratios_mensais

    recomputar_ratios_mensais(empresa_id)
    r.anomalias = detectar_e_persistir(empresa_id)["total"]

    # ── passo 7.5: governança ($0 no CP-LG-0 — no-op; LG-1+ calcula Proximity/Gini
    # com skip por hash, reusando a série de ratios_mensais já recomputada acima) ──
    from src.governanca.metricas import recalcular_governanca

    recalcular_governanca(empresa_id, skip_unchanged=True)

    # diagnóstico (Sonnet, skip por hash): só os subpilares que mudaram.
    from src.diagnostico.leituras import gerar_e_persistir_diagnostico

    md = gerar_e_persistir_diagnostico(empresa_id, None, skip_unchanged=True)
    r.diagnostico_gerados = md["gerados"]
    r.diagnostico_pulados = md["pulados"]

    # perspectivas (Sonnet, incremental: classifica só ações sem perspectiva).
    from src.planos.perspectiva import classificar_perspectivas

    mp = classificar_perspectivas(empresa_id)

    # sugestões estruturais (Sonnet, skip por hash).
    from src.planos.sugestoes import gerar_e_persistir_sugestoes

    ms = gerar_e_persistir_sugestoes(empresa_id, None, skip_unchanged=True)
    r.perspectivas_classificadas = mp["classificados"]
    r.sugestoes_subpilares = ms["subpilares"]
    r.sugestoes_geradas = ms["sugestoes"]
    r.sugestoes_pulados = ms["pulados"]

    # desfecho RA já foi classificado na CABEÇA (custo já no odômetro).
    from src.custos.odometro import PRECO_HAIKU

    if rp.catalogo:
        od.medido("encaixe_catalogo", rp.encaixe_in, rp.encaixe_out, PRECO_HAIKU)
    else:
        od.estimado(
            "rotulagem_temas",
            rp.custo_usd_acumulado,
            "clusters estimados × CUSTO_USD_POR_ROTULAGEM (conta fixa do pipeline de temas)",
        )

    od.medido("cruzamentos_semanticos", rsem.input_tokens, rsem.output_tokens, PRECO_HAIKU)
    od.medido("acoes", ra.input_tokens, ra.output_tokens)
    od.medido("leituras_diagnosticas", md["in"], md["out"])
    od.medido("perspectivas", mp["in"], mp["out"])
    od.medido("sugestoes_estruturais", ms["in"], ms["out"])

    # ── Escopo loja (Bloco 9 / CP-A5): diagnóstico + sugestões por loja ≥30 ──
    from src.diagnostico.leituras import lojas_qualificadas
    from src.utils.db import db_session

    with db_session() as s:
        lojas = lojas_qualificadas(s, empresa_id)
    r.lojas_qualificadas = len(lojas)
    for lid in lojas:
        mdl = gerar_e_persistir_diagnostico(empresa_id, local_id=lid, skip_unchanged=True)
        msl = gerar_e_persistir_sugestoes(empresa_id, local_id=lid, skip_unchanged=True)
        r.loja_diag_gerados += mdl["gerados"]
        r.loja_diag_pulados += mdl["pulados"]
        r.loja_sug_geradas += msl["sugestoes"]
        r.loja_sug_pulados += msl["pulados"]
        od.medido("leituras_diagnosticas_loja", mdl["in"], mdl["out"])
        od.medido("sugestoes_estruturais_loja", msl["in"], msl["out"])

    # ── Relatórios (B1'..B4 + B5 Governança) — pré-aquece cache dos 5 PDFs.
    # Cada montar_dados já faz skip por dados_hash em relatorio_cache; aqui só
    # garantimos que o cache fique quente para a UI/download não esperar LLM.
    # Custo recorrente: $0 quando nada mudou.

    from src.relatorios.diagnostico_longitudinal import montar_dados as _b4
    from src.relatorios.diagnostico_pontual import montar_dados as _b2
    from src.relatorios.painel_governanca import montar_dados as _b5
    from src.relatorios.plano_executivo import montar_dados as _b3
    from src.relatorios.resumo_executivo import montar_dados as _b1

    def _aquecer(fn):
        # painel_nivel1 (chamado dentro de cada montar_dados) precisa de request
        # context + sessão autenticada. No pipeline noturno, simulamos admin.
        from src.utils.contexto_pipeline import contexto_admin

        with contexto_admin(empresa_id):
            return fn(empresa_id)

    for _fn in (_b1, _b2, _b3, _b4, _b5):  # B5 (Governança) = $0 LLM
        try:
            d_ = _aquecer(_fn)
            ti_ = int(d_.get("tokens_in", 0) or 0)
            to_ = int(d_.get("tokens_out", 0) or 0)
            r.relatorios_aquecidos += 1
            r.relatorios_tokens_in += ti_
            r.relatorios_tokens_out += to_
            od.medido(f"relatorio_{_fn.__module__.rsplit('.', 1)[-1]}", ti_, to_)
        except Exception as exc:  # noqa: BLE001
            r.relatorios_falhas += 1
            logger.warning(f"[pos-coleta] relatorio {_fn.__module__}: {type(exc).__name__}: {exc}")

    # ── Leitura editorial das anomalias (Bloco 8 / PA.5): gera SÓ o delta
    # (apenas_sem_leitura → IS NULL; a detecção preserva a leitura já paga das
    # re-detectadas, então só as recém-detectadas entram). limite=50 = teto de
    # segurança por coleta — em regime usa <<50. Isolado em try/except próprio:
    # falha aqui (ex.: Sonnet timeout/rate-limit fora do loop) NÃO derruba o
    # pós-coleta. A função já tem try/except por anomalia (falha 1 não aborta o
    # resto). É o último passo — nada downstream depende da leitura. ──
    try:
        from src.anomalias.editorial import gerar_e_persistir_leituras

        ml = gerar_e_persistir_leituras(empresa_id, limite=50, apenas_sem_leitura=True)
        r.anomalias_leituras_geradas = ml["gerados"]
        r.anomalias_leituras_falhas = ml["falhas"]
        od.medido("leituras_anomalias", ml["in"], ml["out"])
    except Exception as exc:  # noqa: BLE001
        logger.warning(f"[pos-coleta] leituras anomalias: {type(exc).__name__}: {exc}")

    r.custo_estimado_usd = round(od.total, 4)
    od.gravar(empresa_id, "pos_coleta", cauda_executou=True)
    # Chegou ao fim = 'completo' — SALVO falha sistêmica da rotulagem (LLM caiu na
    # rodada): aí o status é 'falha_sistemica' (o dado se auto-corrige na próxima coleta,
    # mas o operador precisa saber que o "0 temas" de hoje é infra, não realidade). Se o
    # processo morre antes daqui (redeploy), fica 'rodando' e o watchdog trata.
    from src.temas.watchdog import pendencias_pos_coleta as _pend

    if r.falha_sistemica:
        _marcar_pos_coleta_status(
            empresa_id, "falha_sistemica", _pend(empresa_id), motivo=r.falha_sistemica_motivo
        )
    else:
        _marcar_pos_coleta_status(empresa_id, "completo", _pend(empresa_id))
    return r
