"""Encaixe no catálogo de rupturas (28/11/2026): cada comentário vai para UMA linha fixa.

O classificador já decidiu a posição (subpilar) e o tipo; o encaixe não contesta (decisão do
Alexandre, 28/11). Ele recebe só as linhas daquela posição e daquele lado
(``catalogo.linhas_para``) e devolve o código da linha, "sem_assunto" ou "nao_cabe".

Diferente do agrupamento antigo, o encaixe só processa comentário NOVO (``catalogo_destino``
NULL), uma vez, e nunca apaga vínculo: o nome do tema é a linha, e ela não muda de rodada para
rodada. Resposta com o texto da linha no lugar do código é aceita como o código dela (na
medição 9 de 28/11, as 80 respostas "inválidas" eram isso).

Conversível, inativo e sem_lastro não têm linha: recebem destino "fora" (não voltam à fila).
Quem muda o subpilar ou o tipo de um comentário precisa zerar ``catalogo_destino``.
"""

from __future__ import annotations

import json
import logging
from typing import Any, Callable, Dict, List, Optional, Tuple

from src.temas.catalogo import LINHAS, eh_generica, linhas_para

logger = logging.getLogger(__name__)

LOTE = 25
TEXTO_MAX = 600
SAIDA_POR_COMENTARIO = 64  # teto de tokens de saída por comentário no max_tokens do lote
SEM_ASSUNTO, NAO_CABE, FORA = "sem_assunto", "nao_cabe", "fora"
ORIGEM_VINCULO = "catalogo"

PROMPT = """Você encaixa comentários de clientes numa LISTA FIXA de linhas. Cada linha \
descreve, na voz do cliente, uma forma de uma expectativa ser quebrada ou cumprida. Cada \
comentário vem com id e texto.

Linhas (código · linha):
{catalogo}

Para cada comentário, escolha UM destino:
- o código da linha que descreve o que o comentário conta. A linha que descreve o que \
aconteceu tem prioridade, mesmo quando o comentário também diz "ótimo atendimento" ou \
"péssimo atendimento";
- a linha genérica só quando nenhuma outra linha descreve o comentário;
- "sem_assunto" só quando o comentário não fala do atendimento nem do que aconteceu \
("recomendo", "ótimo", "nota 10");
- "nao_cabe" quando o comentário conta o que aconteceu, mas nenhuma linha descreve isso. Não force.

Responda só com JSON, sem texto fora dele:
{{"r": [{{"id": 123, "linha": "<código>"}}, {{"id": 124, "linha": "nao_cabe"}}]}}"""


def sistema(linhas: List[Tuple[str, str]]) -> str:
    return PROMPT.format(catalogo="\n".join(f"{c} · {t}" for c, t in linhas))


def normalizar_destino(raw: Any, linhas: List[Tuple[str, str]]) -> Optional[str]:
    """Código da linha, SEM_ASSUNTO, NAO_CABE ou None (inválido). Aceita o código exato ou o
    texto exato da linha (com ou sem o ponto final); nada além disso."""
    if not isinstance(raw, str):
        return None
    x = raw.strip()
    if x in (SEM_ASSUNTO, NAO_CABE):
        return x
    codigos = {c for c, _t in linhas}
    if x in codigos:
        return x
    por_texto = {t.rstrip("."): c for c, t in linhas}
    return por_texto.get(x.rstrip("."))


def _ler_resposta(texto: str) -> Dict[str, Any]:
    raw = texto.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return {str(x.get("id")): x.get("linha") for x in json.loads(raw)["r"]}


def encaixar_lote(
    cliente, linhas: List[Tuple[str, str]], itens: List[Tuple[int, str]]
) -> Tuple[Dict[int, Optional[str]], int, int]:
    """Uma chamada (Haiku) para até ``LOTE`` comentários do mesmo balde (posição + lado).
    Devolve ``({id: destino|None}, tokens_in, tokens_out)``. Falha de chamada ou de leitura
    deixa todos None (voltam na próxima rodada) e é registrada no log."""
    from src.classifier.classifier_v3 import HAIKU_MODEL

    conteudo = json.dumps(
        [{"id": i, "texto": (t or "").strip()[:TEXTO_MAX]} for i, t in itens], ensure_ascii=False
    )
    try:
        r = cliente.messages.create(
            model=HAIKU_MODEL,
            max_tokens=len(itens) * SAIDA_POR_COMENTARIO,
            system=sistema(linhas),
            messages=[{"role": "user", "content": conteudo}],
        )
    except Exception as exc:  # noqa: BLE001 — a rodada segue; o lote volta na próxima
        logger.warning(f"[encaixe] chamada falhou ({len(itens)} comentários): {exc}")
        return {i: None for i, _t in itens}, 0, 0
    tin, tout = int(r.usage.input_tokens or 0), int(r.usage.output_tokens or 0)
    try:
        dado = _ler_resposta(r.content[0].text)
    except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        logger.warning(f"[encaixe] resposta ilegível ({len(itens)} comentários): {exc}")
        return {i: None for i, _t in itens}, tin, tout
    return {i: normalizar_destino(dado.get(str(i)), linhas) for i, _t in itens}, tin, tout


def _soltar_vinculos(s, verbatim_ids: List[int]) -> None:
    """Apaga o vínculo de catálogo que o comentário tinha antes do novo destino (ele só existe
    se o comentário foi reclassificado depois de encaixado). Só a origem do catálogo."""
    from src.models.temas import VerbatimTema

    if verbatim_ids:
        s.query(VerbatimTema).filter(
            VerbatimTema.verbatim_id.in_(verbatim_ids), VerbatimTema.origem == ORIGEM_VINCULO
        ).delete(synchronize_session=False)


def _tema_da_linha(s, empresa_id: int, codigo: str, cache: Dict[str, int]) -> int:
    """Id do tema-linha da empresa (cria na primeira vez; reativa se estava inativo)."""
    from src.models.temas import Tema

    if codigo in cache:
        return cache[codigo]
    _c, sub, lado, texto = next(x for x in LINHAS if x[0] == codigo)
    t = s.query(Tema).filter_by(empresa_id=empresa_id, slug=codigo.lower()).first()
    if t is None:
        t = Tema(empresa_id=empresa_id, slug=codigo.lower(), nome=texto)
        s.add(t)
    t.nome, t.codigo, t.subpilar, t.lado = texto, codigo, sub, lado
    t.generica, t.ativo = eh_generica(texto), True
    s.flush()
    cache[codigo] = t.id
    return t.id


def reabrir_baldes(empresa_id: int, baldes: List[Tuple[str, str]]) -> Dict[str, Any]:
    """Devolve à fila do encaixe os comentários de texto das posições e tipos em ``baldes``
    (ex.: ``[("Pa1", "detrator")]``) e inativa, sem apagar, os temas dos códigos aposentados.
    Para quando o catálogo muda (30/11/2026): uma linha nova disputa com todas as da posição, com
    a genérica e com "não cabe", então o balde inteiro volta, não só quem estava na linha que
    saiu. Solta os vínculos de catálogo desses comentários (quem falhar no encaixe aparece como
    pendente, não preso a uma linha que não existe mais). Não chama o modelo."""
    from sqlalchemy import and_, or_

    from src.models.temas import Tema
    from src.models.verbatim import Verbatim
    from src.temas.catalogo import APOSENTADOS
    from src.utils.db import db_session

    with db_session() as s:
        cond = or_(*[and_(Verbatim.subpilar == sub, Verbatim.tipo == tipo) for sub, tipo in baldes])
        ids = [
            i
            for (i,) in s.query(Verbatim.id).filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.catalogo_destino.isnot(None),
                cond,
            )
        ]
        _soltar_vinculos(s, ids)
        if ids:
            s.query(Verbatim).filter(Verbatim.id.in_(ids)).update(
                {Verbatim.catalogo_destino: None}, synchronize_session=False
            )
        inativados = (
            s.query(Tema)
            .filter(
                Tema.empresa_id == empresa_id,
                Tema.codigo.in_(list(APOSENTADOS)),
                Tema.ativo.is_(True),
            )
            .update({Tema.ativo: False}, synchronize_session=False)
        )
    return {"reabertos": len(ids), "temas_inativados": inativados}


def encaixar_empresa(
    empresa_id: int,
    *,
    limite: Optional[int] = None,
    dry_run: bool = False,
    cliente=None,
    progresso: Optional[Callable[[int, int], None]] = None,
) -> Dict[str, Any]:
    """Encaixa os comentários da empresa ainda sem destino. Grava lote a lote (retomável).

    ``dry_run``: só conta o que entraria (comentários e lotes por balde), sem chamar o modelo
    e sem gravar. Retorna métricas: encaixados, genericos, sem_assunto, nao_cabe, invalidos,
    fora, lotes, lotes_falhos, in, out."""
    from sqlalchemy import func

    from src.models.local import Local
    from src.models.temas import VerbatimTema
    from src.models.verbatim import Verbatim
    from src.temas.pipeline import _bucket_chave
    from src.utils.db import db_session

    m: Dict[str, Any] = dict.fromkeys(
        (
            "encaixados",
            "genericos",
            SEM_ASSUNTO,
            NAO_CABE,
            "invalidos",
            FORA,
            "lotes",
            "lotes_falhos",
            "in",
            "out",
        ),
        0,
    )
    with db_session() as s:
        q = (
            s.query(
                Verbatim.id, Verbatim.texto, Verbatim.subpilar, Verbatim.tipo, Local.agrupamento_id
            )
            .outerjoin(Local, Local.id == Verbatim.local_id)
            .filter(
                Verbatim.empresa_id == empresa_id,
                Verbatim.tem_texto.is_(True),
                Verbatim.subpilar.isnot(None),
                Verbatim.tipo.isnot(None),
                Verbatim.catalogo_destino.is_(None),
                func.length(func.trim(Verbatim.texto)) > 0,
            )
            .order_by(Verbatim.id)
        )
        if limite:
            q = q.limit(limite)
        pendentes = q.all()

    baldes: Dict[Tuple[str, str], List[Any]] = {}
    fora = []
    for row in pendentes:
        if linhas_para(row.subpilar, row.tipo):
            baldes.setdefault((row.subpilar, row.tipo), []).append(row)
        else:
            fora.append(row.id)
    lotes = [
        (k, rows[i : i + LOTE])  # noqa: E203 — fatia no estilo do black
        for k, rows in baldes.items()
        for i in range(0, len(rows), LOTE)
    ]
    m["lotes"], m[FORA] = len(lotes), len(fora)
    m["comentarios"] = sum(len(v) for v in baldes.values())
    if dry_run:
        return m

    if fora:
        with db_session() as s:
            _soltar_vinculos(s, fora)
            s.query(Verbatim).filter(Verbatim.id.in_(fora)).update(
                {Verbatim.catalogo_destino: FORA}, synchronize_session=False
            )

    if cliente is None:
        from src.classifier.classifier_v3 import _get_client

        cliente = _get_client()
    temas: Dict[str, int] = {}
    for n, ((sub, tipo), rows) in enumerate(lotes, 1):
        linhas = linhas_para(sub, tipo)
        dest, tin, tout = encaixar_lote(cliente, linhas, [(r.id, r.texto) for r in rows])
        m["in"] += tin
        m["out"] += tout
        if all(v is None for v in dest.values()):
            m["lotes_falhos"] += 1
        with db_session() as s:
            _soltar_vinculos(s, [r.id for r in rows if dest.get(r.id) is not None])
            for r in rows:
                d = dest.get(r.id)
                if d is None:
                    m["invalidos"] += 1
                    continue
                if d in (SEM_ASSUNTO, NAO_CABE):
                    m[d] += 1
                else:
                    s.add(
                        VerbatimTema(
                            verbatim_id=r.id,
                            tema_id=_tema_da_linha(s, empresa_id, d, temas),
                            confianca=1.0,
                            origem=ORIGEM_VINCULO,
                            bucket_chave=_bucket_chave(r.agrupamento_id, sub, tipo),
                        )
                    )
                    m["encaixados"] += 1
                    m["genericos"] += eh_generica(dict(linhas)[d])
                s.query(Verbatim).filter(Verbatim.id == r.id).update(
                    {Verbatim.catalogo_destino: d}, synchronize_session=False
                )
        if progresso:
            progresso(n, len(lotes))
    return m
