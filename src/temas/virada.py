"""Virada de uma empresa para o catálogo de rupturas (fatia 1b, 29/11/2026). Uma vez só.

Ordem (cada passo retoma de onde parou se for interrompido):
  1. reclassifica, com o prompt atual (v3.4), os comentários de texto classificados por versão
     anterior — UM POR VEZ (não em lote: o lote não para no meio), com duas travas: para se o
     cache do prompt não estiver sendo lido, e para quando o gasto MEDIDO chega ao limite;
  2. só com a reclassificação completa: liga a chave ``temas_catalogo`` e inativa (não apaga)
     os temas do agrupamento antigo — fora os criados à mão e os declarados em pesquisa — e
     recalcula INTEIRA a série mensal de ratios (``ratios_mensais``): o incremental da
     pós-coleta só refaz mês com coleta nova ou reclassificação manual (``reclassificado_em``),
     e a virada não marca nenhuma das duas (29/11: 364 de 833 células ficaram velhas);
  3. encaixa os comentários nas linhas (``encaixe.encaixar_empresa``);
  4. roda a pós-coleta completa (temas pelo catálogo, anomalias com a trava da troca de régua,
     leituras, sugestões, relatórios) — o custo dela vai ao odômetro pela própria pós-coleta.

``simular`` não chama o modelo: conta os alvos e mede a entrada com ``count_tokens`` (grátis).
"""

from __future__ import annotations

import logging
from typing import Any, Callable, Dict, List, Optional

logger = logging.getLogger(__name__)

CAMBIO = 5.80  # R$/US$ fixo (feedback_cambio_fixo)
SAIDA_EST_CLASSIF = 200  # tokens de saída por classificação (JSON com justificativa)
# Com o prompt fixo (~13 mil tokens) lido do cache a 10%, uma classificação Haiku custa perto de
# US$ 0,003 (teste de 28/11: R$ 13,51 por 1.004 chamadas ≈ US$ 0,0023). Sem cache passa de
# US$ 0,014. A média das primeiras chamadas acima disto = cache não está sendo lido → para.
LIMIAR_SEM_CACHE_USD = 0.008
CHAMADAS_PARA_JULGAR_CACHE = 5


class ViradaParada(Exception):
    """A virada parou numa trava; o que foi feito fica gravado e a próxima execução retoma."""


def alvos_reclassificacao(empresa_id: int) -> List[int]:
    """Comentários de TEXTO classificados pelo classificador numa versão anterior à atual.
    Ficam fora: os sem texto (nota redistribuída), os de outra origem de classificação
    (pesquisa, heurística de nota) e os ainda pendentes (a pós-coleta classifica)."""
    from sqlalchemy import func

    from src.classifier.classifier_v3 import PROMPT_VERSAO
    from src.models.verbatim import Verbatim
    from src.utils.db import db_session

    with db_session() as s:
        return [
            i
            for (i,) in s.query(Verbatim.id)
            .filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.tem_texto.is_(True),
                func.length(func.trim(Verbatim.texto)) > 0,
                Verbatim.prompt_versao.like("v3.%"),
                Verbatim.prompt_versao != PROMPT_VERSAO,
            )
            .order_by(Verbatim.id)
        ]


def simular(empresa_id: int, *, cliente=None) -> Dict[str, Any]:
    """Quanto a virada custa, sem chamar o modelo. Reclassificação: entrada medida por
    ``count_tokens`` (prompt fixo uma vez + texto de cada comentário), saída estimada; previsto
    com o prompt lido do cache a 10% e teto sem cache. Encaixe: lotes medidos pela posição e tipo
    de HOJE (depois da reclassificação muda um pouco)."""
    import json

    from src.classifier import classifier_v3 as CV
    from src.models.empresa import Empresa
    from src.models.verbatim import Verbatim
    from src.temas.catalogo import linhas_para
    from src.temas.encaixe import LOTE, SAIDA_POR_COMENTARIO, TEXTO_MAX, encaixar_empresa, sistema
    from src.temas.pos_coleta import _carregar_contexto
    from src.utils.db import db_session

    cli = cliente or CV._get_client()
    ids = alvos_reclassificacao(empresa_id)
    with db_session() as s:
        emp = s.get(Empresa, empresa_id)
        ctx = _carregar_contexto(s, empresa_id)
        textos = [
            (r.texto, r.fonte_id, r.local_id)
            for r in s.query(Verbatim.texto, Verbatim.fonte_id, Verbatim.local_id).filter(
                Verbatim.id.in_(ids)
            )
        ]
        ja_virou = bool(emp.temas_catalogo)
    fixo = cli.messages.count_tokens(
        model=CV.HAIKU_MODEL,
        system=CV._build_system_blocks(ctx["setor"]),
        messages=[{"role": "user", "content": "."}],
    ).input_tokens
    texto_tokens = 0
    for texto, fonte_id, local_id in textos:
        user = CV._build_user_prompt(
            texto=texto[: CV.MAX_TEXTO_CHARS],
            empresa_nome=ctx["nome"],
            empresa_setor=ctx["setor"],
            fonte_tipo=ctx["fontes"].get(fonte_id),
            local_nome=ctx["locais"].get(local_id),
            etapas=ctx.get("jornada_rotulos") or None,
        )
        texto_tokens += cli.messages.count_tokens(
            model=CV.HAIKU_MODEL, system=".", messages=[{"role": "user", "content": user}]
        ).input_tokens
    n = len(textos)
    reclass = (
        (max(n - 1, 0)) * fixo * 0.10 + fixo * 1.25 + texto_tokens + n * SAIDA_EST_CLASSIF * 5.0
    ) / 1e6
    reclass_teto = (n * fixo + texto_tokens + n * 2 * SAIDA_EST_CLASSIF * 5.0) / 1e6

    enc = encaixar_empresa(empresa_id, dry_run=True)
    with db_session() as s:
        pend = (
            s.query(Verbatim.id, Verbatim.texto, Verbatim.subpilar, Verbatim.tipo)
            .filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.tem_texto.is_(True),
                Verbatim.catalogo_destino.is_(None),
                Verbatim.subpilar.isnot(None),
            )
            .all()
        )
    baldes: Dict[tuple, list] = {}
    for r in pend:
        if linhas_para(r.subpilar, r.tipo):
            baldes.setdefault((r.subpilar, r.tipo), []).append(r)
    enc_in = 0
    for (sub, tipo), rows in baldes.items():
        for i in range(0, len(rows), LOTE):
            lote = rows[i : i + LOTE]  # noqa: E203
            enc_in += cli.messages.count_tokens(
                model=CV.HAIKU_MODEL,
                system=sistema(linhas_para(sub, tipo)),
                messages=[
                    {
                        "role": "user",
                        "content": json.dumps(
                            [{"id": x.id, "texto": (x.texto or "")[:TEXTO_MAX]} for x in lote],
                            ensure_ascii=False,
                        ),
                    }
                ],
            ).input_tokens
    n_enc = sum(len(v) for v in baldes.values())
    encx = (enc_in + n_enc * 32 * 5.0) / 1e6
    encx_teto = (enc_in + n_enc * SAIDA_POR_COMENTARIO * 5.0) / 1e6
    return {
        "ja_virou": ja_virou,
        "reclassificar": n,
        "prompt_fixo_tokens": fixo,
        "texto_tokens": texto_tokens,
        "reclass_usd": reclass,
        "reclass_teto_usd": reclass_teto,
        "encaixar": n_enc,
        "encaixe_lotes": enc["lotes"],
        "encaixe_usd": encx,
        "encaixe_teto_usd": encx_teto,
        "fora_do_encaixe": enc["fora"],
    }


def _reclassificar(
    empresa_id: int, ids: List[int], limite_usd: float, progresso: Optional[Callable] = None
) -> Dict[str, Any]:
    from src.classifier.classifier_v3 import classificar
    from src.models.verbatim import Verbatim
    from src.temas.pos_coleta import _aplicar_resultado, _carregar_contexto
    from src.utils.db import db_session

    with db_session() as s:
        ctx = _carregar_contexto(s, empresa_id)
    m: Dict[str, Any] = {"feitos": 0, "mudaram": 0, "falhas": 0, "usd": 0.0, "parou": None}
    for k, vid in enumerate(ids, 1):
        if m["usd"] >= limite_usd:
            m["parou"] = f"limite de gasto (US$ {limite_usd:.2f}) atingido"
            break
        with db_session() as s:
            v = s.get(Verbatim, vid)
            antes = (v.subpilar, v.tipo)
            try:
                r = classificar(
                    texto=v.texto,
                    empresa_nome=ctx["nome"],
                    empresa_setor=ctx["setor"],
                    fonte_tipo=ctx["fontes"].get(v.fonte_id),
                    local_nome=ctx["locais"].get(v.local_id),
                    etapas=ctx.get("jornada_rotulos") or None,
                )
            except Exception as exc:  # noqa: BLE001 — um comentário não derruba a virada
                m["falhas"] += 1
                logger.warning(f"[virada] v{vid}: {type(exc).__name__}: {exc}")
                continue
            _aplicar_resultado(v, r)
            m["mudaram"] += (r.subpilar, r.tipo) != antes
        m["feitos"] += 1
        m["usd"] += float(getattr(r, "custo_usd", 0.0) or 0.0)
        if (
            m["feitos"] == CHAMADAS_PARA_JULGAR_CACHE
            and m["usd"] / m["feitos"] > LIMIAR_SEM_CACHE_USD
        ):
            m["parou"] = (
                f"cache não está sendo lido (média US$ {m['usd'] / m['feitos']:.4f} por "
                f"classificação nas {m['feitos']} primeiras)"
            )
            break
        if progresso:
            progresso("reclassificar", k, len(ids), m["usd"])
    return m


def _inativar_temas_agrupados(empresa_id: int) -> int:
    """Inativa (``ativo=False``, não apaga) os temas do agrupamento antigo. Ficam ativos os
    temas do catálogo, os criados à mão e os declarados em pergunta de pesquisa (mesmas
    exceções do ``pipeline._desativar_sem_vinculo``)."""
    from src.models.pesquisa import Pesquisa, PesquisaPergunta
    from src.models.temas import Tema
    from src.temas.slug import slugify
    from src.utils.db import db_session

    with db_session() as s:
        declarados = {
            slugify(nome)
            for (nome,) in s.query(PesquisaPergunta.tema_declarado)
            .join(Pesquisa, Pesquisa.id == PesquisaPergunta.pesquisa_id)
            .filter(Pesquisa.empresa_id == empresa_id, PesquisaPergunta.tema_declarado.isnot(None))
        }
        alvos = [
            t.id
            for t in s.query(Tema).filter(
                Tema.empresa_id == empresa_id,
                Tema.ativo.is_(True),
                Tema.codigo.is_(None),
                Tema.criado_por.is_(None),
            )
            if t.slug not in declarados
        ]
        if alvos:
            s.query(Tema).filter(Tema.id.in_(alvos)).update(
                {Tema.ativo: False}, synchronize_session=False
            )
    return len(alvos)


def executar(
    empresa_id: int,
    *,
    limite_usd: float,
    progresso: Optional[Callable] = None,
    rodar_pos_coleta: bool = True,
) -> Dict[str, Any]:
    """Faz a virada. ``limite_usd`` cobre reclassificação + encaixe (gasto MEDIDO); a
    pós-coleta tem o próprio registro no odômetro. Levanta ``ViradaParada`` numa trava, com o
    feito gravado; rodar de novo retoma."""
    from src.custos.odometro import PRECO_HAIKU, Odometro
    from src.models.empresa import Empresa
    from src.temas.encaixe import encaixar_empresa
    from src.utils.db import db_session

    od = Odometro()
    res: Dict[str, Any] = {}
    try:
        ids = alvos_reclassificacao(empresa_id)
        rc = _reclassificar(empresa_id, ids, limite_usd, progresso)
        res["reclassificacao"] = rc
        od.medido_usd(
            "reclassificacao_v34",
            rc["usd"],
            "soma do custo_usd do classificador (usage da API, preço do cache)",
        )
        if rc["parou"] or alvos_reclassificacao(empresa_id):
            raise ViradaParada(
                f"reclassificação incompleta ({rc['feitos']} de {len(ids)}): "
                f"{rc['parou'] or 'faltaram comentários'}. A chave NÃO foi ligada."
            )
        with db_session() as s:
            s.get(Empresa, empresa_id).temas_catalogo = True
        res["temas_inativados"] = _inativar_temas_agrupados(empresa_id)
        from src.anomalias.ratios import recomputar_ratios_mensais

        res["ratios_mensais"] = recomputar_ratios_mensais(empresa_id, full=True)
        if rc["usd"] >= limite_usd:
            raise ViradaParada("limite de gasto atingido antes do encaixe; a chave está ligada")
        enc = encaixar_empresa(empresa_id)
        res["encaixe"] = enc
        od.medido("encaixe_catalogo", enc["in"], enc["out"], PRECO_HAIKU)
    finally:
        od.gravar(empresa_id, "virada_catalogo")
        res["usd_medido"] = od.usd_medido
    if rodar_pos_coleta:
        from src.temas.pos_coleta import executar_pos_coleta

        res["pos_coleta"] = executar_pos_coleta(empresa_id, force=True)
    return res
