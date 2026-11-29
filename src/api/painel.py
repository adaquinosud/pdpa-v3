"""Painel Executivo (Bloco 5) — endpoints de agregação por pilar/subpilar.

Dois endpoints expostos via blueprint, registrados sob ``/api/empresas``:

- ``GET /api/empresas/<id>/painel/nivel1`` — totais por pilar (P, D, Pa, A).
- ``GET /api/empresas/<id>/painel/nivel2`` — matriz subpilar × tipo (12×3).

Decisão arquitetural CP1: **runtime, sem materialização**. SQLite resolve
``GROUP BY subpilar, tipo`` em ms para volumes < 500k verbatins. Quando o
volume justificar, materializamos via job + tabela ``painel_snapshot``
(pendência registrada em PENDENCIAS_TECNICAS.md).

Filtros aceitos via query string:

- ``agrupamento_id`` (int) — restringe a verbatins de locais do agrupamento
- ``local_id`` (int) — restringe a um local específico
- ``fonte_id`` (int) — restringe a uma fonte específica
- ``periodo`` (str) — ``"7d"``, ``"30d"``, ``"90d"``, ``"6m"``, ``"12m"``
  ou ``"15m"`` (Manual Cap. 4). Calcula ``data_inicio = hoje−N`` e filtra
  ``Verbatim.data_criacao_original >= data_inicio``. Vazio = tudo.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Tuple

from flask import Blueprint, jsonify, request
from sqlalchemy import func

from src.api.engajamento import VOLUME_CONFIANCA_ALTA, engajamento_escopo
from src.utils.sql import fmt_ano_mes
from src.auth import cliente_pode_ver_empresa
from src.models.local import Local
from src.models.verbatim import Verbatim
from src.utils.db import db_session


painel_bp = Blueprint("painel", __name__)


# ── Mapeamento subpilar → pilar ────────────────────────────────────────

PILAR_DE_SUBPILAR: Dict[str, str] = {
    "P1": "P",
    "P2": "P",
    "P3": "P",
    "D1": "D",
    "D2": "D",
    "D3": "D",
    "Pa1": "Pa",
    "Pa2": "Pa",
    "Pa3": "Pa",
    "A1": "A",
    "A2": "A",
    "A3": "A",
    # sem_lastro fica de fora dos 4 pilares (vai pra "outros")
}

PILARES_ORDEM = ["P", "D", "Pa", "A"]
# Nomenclatura oficial PDPA Loyall. Fonte canônica:
# data/PDPA_Manual_Operacao_v13.docx, Capítulo 2.
NOME_PILAR = {
    "P": "Precisão",
    "D": "Disponibilidade",
    "Pa": "Parceria",
    "A": "Aconselhamento",
}
SUBPILARES_ORDEM = [
    "P1",
    "P2",
    "P3",
    "D1",
    "D2",
    "D3",
    "Pa1",
    "Pa2",
    "Pa3",
    "A1",
    "A2",
    "A3",
]
# Manual PDPA v3, Capítulo 2 — nomes oficiais.
NOME_SUBPILAR = {
    "P1": "Calibração da Promessa",
    "P2": "Qualidade da Entrega",
    "P3": "Consistência ao Longo do Tempo",
    "D1": "Acessibilidade",
    "D2": "Eficácia Operacional",
    "D3": "Proatividade Estruturada",
    "Pa1": "Empatia Comercial",
    "Pa2": "Mutualidade",
    "Pa3": "Comprometimento Relacional",
    "A1": "Exemplo",
    "A2": "Orientação",
    "A3": "Recomendação Proativa",
}
TIPOS_ORDEM = ["promotor", "conversivel", "detrator", "inativo"]


# ── Ratio P/D (Manual Cap. 4) ─────────────────────────────────────────

RATIO_CAP_SUPERIOR = 9.99
RATIO_CAP_INFERIOR = 0.0


def calcular_ratio(promotor: int, detrator: int) -> float:
    """Ratio P/D conforme Manual Cap. 4.

    - Zero detratores → cap 9.99 (saturação positiva máxima).
    - Zero promotores → 0.0 (sinal crítico).
    - Caso normal: promotor / detrator, com cap em 9.99.
    """
    if promotor == 0 and detrator == 0:
        return 0.0
    if detrator == 0:
        return RATIO_CAP_SUPERIOR
    if promotor == 0:
        return RATIO_CAP_INFERIOR
    return min(RATIO_CAP_SUPERIOR, round(promotor / detrator, 2))


def tem_sinal_pd(promotor: int, detrator: int) -> bool:
    """Há razão P/D a ler: pelo menos um promotor ou um detrator. Sem os dois (0/0, só
    conversível), ``calcular_ratio`` devolve 0.0, que a faixa leria como crítico — não é
    medição. Fonte única do descarte: gargalo, ferida e a exibição do Diagnóstico usam esta."""
    return promotor + detrator > 0


def _fmt_ratio_num(v: float) -> str:
    """1 casa decimal, vírgula pt-BR; inteiro quando exato (6.0→'6', 1.5→'1,5')."""
    r = round(v, 1)
    if r == int(r):
        return str(int(r))
    return f"{r:.1f}".replace(".", ",")


def sem_detrator(promotor: Optional[int], detrator: Optional[int]) -> bool:
    """Caminho A do teto: há promotor e nenhum detrator — ``calcular_ratio`` devolve 9,99 sem
    dividir nada. A EXIBIÇÃO (tela e papel) diz o fato, "sem detrator", no lugar do número.
    Fonte única dessa decisão; o valor que contas, índices e hashes recebem não muda."""
    return (detrator or 0) == 0 and (promotor or 0) > 0


def pouca_base(total: Optional[int]) -> bool:
    """Volume abaixo do piso de confiança (``VOLUME_CONFIANCA_ALTA``, o corte do selo verde).
    Na EXIBIÇÃO, a faixa (rótulo e cor) dá lugar a "pouca base" em TODAS as faixas — boa ou
    ruim —, e o número fica. Não muda faixa, gargalo nem nenhuma conta."""
    return (total or 0) < VOLUME_CONFIANCA_ALTA


def regra_metrica_para_prompt() -> str:
    """Regra 4 (Alexandre, 10/11/2026): texto do modelo não cita nem recomenda métrica de outra
    metodologia. Fonte única, anexada ao system de todo gerador que escreve texto lido pelo
    cliente. Citar para CONTRASTAR é permitido; como medida, meta ou recomendação, não. Prompt
    fora do hash: anexar não regera nada sozinho."""
    return """

REGRA DE MÉTRICA (obrigatória):
- Não use, cite nem recomende métrica de outra metodologia — NPS, CSAT, CES, "índice de
  satisfação", "nota de satisfação" ou equivalente — como medida, meta, critério de bônus ou
  comissão, ou forma de acompanhar resultado. A medida do PDPA é a razão entre promotores e
  detratores e a posição nos subpilares.
- Só é permitido citar uma dessas métricas para CONTRASTAR com o PDPA (ex.: "onde o NPS vê ruído,
  o PDPA vê oportunidade"), nunca para recomendá-la."""


def regra_numero_para_prompt() -> str:
    """Regra de escrita do teto e do piso para texto gerado por modelo — com o piso lido da
    constante (prompt que reescreve número é fóssil). Anexada ao system prompt pelos geradores
    de texto do relatório; o prompt não entra no hash do pacote, então anexar não deixa nada
    desatualizado (só vale para o que for gerado ou regerado depois)."""
    return f"""

REGRA DE NÚMERO (obrigatória):
- "9.99" nos dados é o TETO do sistema, não uma medida. Nunca escreva 9,99, 9.99 nem "ratio
  máximo". Se o dado mostrar zero detrator, escreva "sem detrator"; se não mostrar quantos
  detratores há, escreva "no teto da régua".
- Volume abaixo de {VOLUME_CONFIANCA_ALTA} manifestações é pouca base: não chame esse pilar ou
  subpilar de forte, excelente, fraco ou crítico — diga que há pouca base para ler a faixa.
- Pilares são quatro (Precisão, Disponibilidade, Parceria, Aconselhamento); os doze códigos
  P1 a A3 são subpilares, com o nome que vier no dado.
- Decimal com vírgula."""


def ratio_em_palavras(
    ratio: float, promotor: Optional[int] = None, detrator: Optional[int] = None
) -> str:
    """Tradução do ratio P/D em linguagem simples (CP-ratio-palavras).

    Com ``promotor``/``detrator`` (o que o cartão tem na mão):
    - sem detrator (caminho A do teto) → "sem detrator"
    - no teto com detrator (caminho B) → "X promotores para cada detrator, acima do teto da
      régua" (X = razão real das contagens; o número exibido ao lado segue no teto)
    Sem as contagens (ex.: telas de pesquisa): ratio ≥ teto → "no teto da régua", que vale nos
    dois caminhos.
    - ratio ≤ 0          → "nenhum promotor"
    - ratio ≥ 1          → "X promotores para cada detrator"
    - ratio < 1          → "1 promotor para cada X detratores"
    X com 1 casa (vírgula pt-BR), inteiro quando exato; singular quando X=1.
    """
    if promotor is not None and detrator is not None:
        if sem_detrator(promotor, detrator):
            return "sem detrator"
        if detrator > 0 and ratio >= RATIO_CAP_SUPERIOR:
            return (
                f"{_fmt_ratio_num(promotor / detrator)} promotores para cada detrator, "
                "acima do teto da régua"
            )
    if ratio >= RATIO_CAP_SUPERIOR:
        return "no teto da régua"
    if ratio <= RATIO_CAP_INFERIOR:
        return "nenhum promotor"
    if ratio >= 1:
        promo = "promotor" if round(ratio, 1) == 1 else "promotores"
        return f"{_fmt_ratio_num(ratio)} {promo} para cada detrator"
    inv = 1 / ratio
    detr = "detrator" if round(inv, 1) == 1 else "detratores"
    return f"1 promotor para cada {_fmt_ratio_num(inv)} {detr}"


def _quarter_de(periodo: str):
    """``'YYYY-MM'`` → ``(ano, quarter 1..4)``. Q1=jan-mar … Q4=out-dez."""
    ano, mes = periodo.split("-")
    return int(ano), (int(mes) - 1) // 3 + 1


def historico_quarters_pilares(s, empresa_id, ag_id=None, local_id=None, n=4):
    """Histórico de ratio P/D por PILAR nos últimos ``n`` quarters COM dado, no
    escopo dado. Lê ``RatioMensal`` (série mensal por loja×subpilar) — $0, sem IA.

    - Ratio do quarter = ponderado por volume: ``Σ promotor ÷ Σ detrator`` dos 3
      meses, agregando os subpilares do pilar E as lojas do escopo (``calcular_ratio``).
    - Escopo: ``local_id`` (loja) tem precedência; senão ``ag_id`` (agrupamento);
      senão empresa inteira (agrega todas as lojas).
    - Retorna ``{pilar: [{"q": "Q3", "ratio": 0.28}, ...]}`` do mais antigo p/ o
      mais recente. Pilar com < 2 quarters é omitido (sem tendência)."""
    from collections import defaultdict

    from src.models.anomalia import RatioMensal

    q = s.query(
        RatioMensal.subpilar,
        RatioMensal.periodo,
        RatioMensal.promotor,
        RatioMensal.detrator,
        RatioMensal.total,
    ).filter(RatioMensal.empresa_id == empresa_id)
    if local_id is not None:
        q = q.filter(RatioMensal.local_id == local_id)
    elif ag_id is not None:
        q = q.filter(RatioMensal.agrupamento_id == ag_id)

    # (pilar, ano, quarter) -> [Σ promotor, Σ detrator, Σ total (todos os tipos)].
    # ``total`` é a coluna já existente de RatioMensal (mesmas linhas do ratio) —
    # nenhuma query/filtro novo, só uma soma a mais.
    acc: Dict[Any, List[int]] = defaultdict(lambda: [0, 0, 0])
    for sub, periodo, prom, det, tot in q.all():
        pilar = PILAR_DE_SUBPILAR.get(sub)
        if pilar is None or not periodo:
            continue
        ano, quarter = _quarter_de(periodo)
        chave = (pilar, ano, quarter)
        acc[chave][0] += prom or 0
        acc[chave][1] += det or 0
        acc[chave][2] += tot or 0

    por_pilar: Dict[str, List] = defaultdict(list)
    for (pilar, ano, quarter), (prom, det, tot) in acc.items():
        por_pilar[pilar].append((ano, quarter, prom, det, tot))

    out: Dict[str, List[Dict[str, Any]]] = {}
    for pilar, linhas in por_pilar.items():
        linhas.sort()  # (ano, quarter) crescente → mais antigo primeiro
        ultimos = linhas[-n:]
        if len(ultimos) < 2:
            continue  # sem tendência
        out[pilar] = [
            {
                "q": f"Q{quarter}",
                "ano": ano,
                "chave": f"{ano}Q{quarter}",  # p/ o hx-get do drawer de detalhe
                "ratio": calcular_ratio(prom, det),
                # contagens do ratio, p/ a exibição dizer "sem detrator" no caminho A do teto
                "prom": prom,
                "det": det,
                "total": tot,  # N de verbatins do quarter (todos os tipos)
            }
            for (ano, quarter, prom, det, tot) in ultimos
        ]
    return out


def _subpilares_do_pilar(pilar: str) -> List[str]:
    return [sp for sp in SUBPILARES_ORDEM if PILAR_DE_SUBPILAR.get(sp) == pilar]


def _meses_do_quarter(ano: int, quarter: int) -> List[str]:
    """['YYYY-MM', x3] dos meses do quarter (Q1=jan-mar … Q4=out-dez)."""
    m0 = (quarter - 1) * 3 + 1
    return [f"{ano}-{m:02d}" for m in (m0, m0 + 1, m0 + 2)]


def _intervalo_quarter(ano: int, quarter: int):
    """(date_inicio, date_fim_exclusivo) do quarter — p/ filtrar datetime."""
    from datetime import date

    m0 = (quarter - 1) * 3 + 1
    ini = date(ano, m0, 1)
    fim = date(ano + 1, 1, 1) if quarter == 4 else date(ano, m0 + 3, 1)
    return ini, fim


def _serie_quarters_pilar(s, empresa_id, pilar, ag_id, local_id):
    """[(ano, quarter, Σprom, Σdet)] do pilar no escopo, ordenado crescente."""
    from collections import defaultdict

    from src.models.anomalia import RatioMensal

    subs = _subpilares_do_pilar(pilar)
    q = s.query(RatioMensal.periodo, RatioMensal.promotor, RatioMensal.detrator).filter(
        RatioMensal.empresa_id == empresa_id, RatioMensal.subpilar.in_(subs)
    )
    if local_id is not None:
        q = q.filter(RatioMensal.local_id == local_id)
    elif ag_id is not None:
        q = q.filter(RatioMensal.agrupamento_id == ag_id)
    acc: Dict[Any, List[int]] = defaultdict(lambda: [0, 0])
    for periodo, prom, det in q.all():
        if not periodo:
            continue
        ano, quarter = _quarter_de(periodo)
        acc[(ano, quarter)][0] += prom or 0
        acc[(ano, quarter)][1] += det or 0
    return sorted((ano, qu, pd[0], pd[1]) for (ano, qu), pd in acc.items())


def _loja_mais_impactou(s, empresa_id, pilar, sel, prev, ag_id, local_id):
    """Loja de maior contribuição (volume × variação de ratio) à variação do pilar
    entre o quarter ``prev`` e ``sel`` (cada um ``(ano, quarter)``). Só lojas com
    dado nos dois quarters. Retorna {nome, ratio, variacao} ou None."""
    from collections import defaultdict

    from src.models.anomalia import RatioMensal
    from src.models.local import Local

    subs = _subpilares_do_pilar(pilar)
    meses_sel = set(_meses_do_quarter(*sel))
    meses_prev = set(_meses_do_quarter(*prev))
    q = s.query(
        RatioMensal.local_id,
        RatioMensal.periodo,
        RatioMensal.promotor,
        RatioMensal.detrator,
    ).filter(
        RatioMensal.empresa_id == empresa_id,
        RatioMensal.subpilar.in_(subs),
        RatioMensal.local_id.isnot(None),
        RatioMensal.periodo.in_(meses_sel | meses_prev),
    )
    if local_id is not None:
        q = q.filter(RatioMensal.local_id == local_id)
    elif ag_id is not None:
        q = q.filter(RatioMensal.agrupamento_id == ag_id)

    sel_acc: Dict[int, List[int]] = defaultdict(lambda: [0, 0])
    prev_acc: Dict[int, List[int]] = defaultdict(lambda: [0, 0])
    for lid, periodo, prom, det in q.all():
        alvo = sel_acc if periodo in meses_sel else prev_acc
        alvo[lid][0] += prom or 0
        alvo[lid][1] += det or 0

    melhor = None  # (|contrib|, lid, ratio_sel, variacao exibida, prom, det)
    for lid, (prom, det) in sel_acc.items():
        if lid not in prev_acc:
            continue  # precisa dos 2 quarters p/ ter variação
        r_sel = calcular_ratio(prom, det)
        r_prev = calcular_ratio(prev_acc[lid][0], prev_acc[lid][1])
        contrib = (prom + det) * (r_sel - r_prev)  # volume × variação
        if melhor is None or abs(contrib) > melhor[0]:
            # Variação EXIBIDA: se um dos lados está sem detrator, não há duas razões a subtrair.
            sd = sem_detrator(prom, det) or sem_detrator(*prev_acc[lid])
            var = None if sd else round(r_sel - r_prev, 2)
            melhor = (abs(contrib), lid, r_sel, var, prom, det)
    if melhor is None:
        return None
    _, lid, r_sel, var, prom, det = melhor
    loc = s.get(Local, lid)
    # prom/det só p/ a exibição ("sem detrator" no caminho A do teto)
    return {
        "nome": loc.nome if loc else f"loja {lid}",
        "ratio": r_sel,
        "variacao": var,
        "prom": prom,
        "det": det,
    }


def _tema_dominante_periodo(s, empresa_id, pilar, ano, quarter, ag_id, local_id):
    """Tema mais frequente nos detratores do pilar no quarter (Verbatim×VerbatimTema
    ×Tema por data). Retorna {nome, volume} ou None."""
    from sqlalchemy import func as _func

    from src.models.local import Local
    from src.models.temas import Tema, VerbatimTema
    from src.models.verbatim import Verbatim
    from src.temas.rotulador import tema_elegivel
    from src.temas.vinculos import vinculo_vivo

    subs = _subpilares_do_pilar(pilar)
    ini, fim = _intervalo_quarter(ano, quarter)
    q = (
        s.query(Tema.nome, _func.count(Verbatim.id))
        .join(VerbatimTema, VerbatimTema.tema_id == Tema.id)
        .join(Verbatim, Verbatim.id == VerbatimTema.verbatim_id)
        .filter(
            Verbatim.empresa_id == empresa_id,
            Verbatim.subpilar.in_(subs),
            Verbatim.tipo == "detrator",
            Verbatim.data_criacao_original >= ini,
            Verbatim.data_criacao_original < fim,
            tema_elegivel(Tema.nome),  # "sem detalhe" não é tema dominante
            vinculo_vivo(),
        )
    )
    if local_id is not None:
        q = q.filter(Verbatim.local_id == local_id)
    elif ag_id is not None:
        q = q.filter(Verbatim.local_id.in_(s.query(Local.id).filter(Local.agrupamento_id == ag_id)))
    linha = q.group_by(Tema.nome).order_by(_func.count(Verbatim.id).desc()).first()
    return {"nome": linha[0], "volume": int(linha[1])} if linha else None


def _anomalia_periodo(s, empresa_id, pilar, ano, quarter, ag_id, local_id):
    """AnomaliaDetectada (severidade ≥ atenção) do pilar no quarter. crítico antes
    de atenção. Retorna {titulo, severidade} ou None."""
    from src.models.anomalia import AnomaliaDetectada
    from src.models.local import Local

    subs = _subpilares_do_pilar(pilar)
    q = s.query(AnomaliaDetectada).filter(
        AnomaliaDetectada.empresa_id == empresa_id,
        AnomaliaDetectada.subpilar.in_(subs),
        AnomaliaDetectada.periodo.in_(_meses_do_quarter(ano, quarter)),
        AnomaliaDetectada.severidade.in_(("atencao", "critico")),
    )
    if local_id is not None:
        q = q.filter(AnomaliaDetectada.local_id == local_id)
    elif ag_id is not None:
        q = q.filter(AnomaliaDetectada.agrupamento_id == ag_id)
    rows = q.all()
    if not rows:
        return None
    ordem = {"critico": 0, "atencao": 1}
    a = min(rows, key=lambda x: (ordem.get(x.severidade, 9), x.periodo or ""))
    nome_sub = NOME_SUBPILAR.get(a.subpilar, a.subpilar)
    loc = s.get(Local, a.local_id) if a.local_id else None
    titulo = f"{loc.nome} · {nome_sub}" if loc else nome_sub
    return {"titulo": titulo, "severidade": a.severidade}


def quarter_detalhe_pilar(s, empresa_id, pilar, ano, quarter, ag_id=None, local_id=None):
    """Detalhe de um quarter de um pilar p/ o drawer (CP-quarter-detalhe), $0:
    variação vs quarter anterior, loja que mais impactou, tema dominante e anomalia.
    Retorna ``None`` se o quarter não tem dado no escopo."""
    serie = _serie_quarters_pilar(s, empresa_id, pilar, ag_id, local_id)
    idx = next((i for i, (a, qu, _, _) in enumerate(serie) if a == ano and qu == quarter), None)
    if idx is None:
        return None
    _a, _qu, prom, det = serie[idx]
    ratio = calcular_ratio(prom, det)

    variacao = None
    loja = None
    if idx > 0:
        pa, pqu, pprom, pdet = serie[idx - 1]
        # Um lado sem detrator (caminho A do teto) → não há variação a medir: delta None e o
        # template diz qual lado. Subtrair o 9,99 inventaria a magnitude.
        sd_atual, sd_ant = sem_detrator(prom, det), sem_detrator(pprom, pdet)
        variacao = {
            "delta": (
                None if (sd_atual or sd_ant) else round(ratio - calcular_ratio(pprom, pdet), 2)
            ),
            "sem_detrator_atual": sd_atual,
            "sem_detrator_anterior": sd_ant,
            "quarter_anterior": f"Q{pqu}",
        }
        loja = _loja_mais_impactou(s, empresa_id, pilar, (ano, quarter), (pa, pqu), ag_id, local_id)

    return {
        "pilar": pilar,
        "pilar_nome": NOME_PILAR.get(pilar, pilar),
        "quarter_label": f"Q{quarter}",
        "ano": ano,
        "ratio": ratio,
        "prom": prom,  # contagens só p/ exibição
        "det": det,
        "variacao": variacao,
        "loja": loja,
        "tema": _tema_dominante_periodo(s, empresa_id, pilar, ano, quarter, ag_id, local_id),
        "anomalia": _anomalia_periodo(s, empresa_id, pilar, ano, quarter, ag_id, local_id),
    }


# Faixas operacionais do ratio — verdade única (ver docs/PROJETO_PDPA.md).
# Lista ordenada de (limite_superior_exclusivo, label); o último (inf) é o teto.
# Centralizado no CP-LG-0 para reuso pela Lente de Governança. NÃO alterar os
# cortes sem reconciliar PROJETO_PDPA.md + a escala Proximity (que é separada).
FAIXAS_RATIO = (
    (0.5, "critico"),
    (1.0, "fraco"),
    (2.0, "atencao"),
    (5.0, "bom"),
    (float("inf"), "excelente"),
)

# Empate P=D → ratio 1,0 (definição do ratio, não artefato de faixa). Abaixo disso o
# subpilar "trava": detratores mandam. Coincide com o teto da faixa "fraco" acima — mas a
# régua canônica é o NÚMERO; a faixa é a tradução (ver eh_elo_travado).
RATIO_EMPATE = 1.0

# Teto da faixa "critico" — lido de FAIXAS_RATIO, nunca reescrito: crítico é ``ratio < 0,5``
# (0,50 exato é fraco).
RATIO_CRITICO = FAIXAS_RATIO[0][0]


def limite_inferior_faixa(faixa: str) -> float:
    """Onde a faixa começa, lido de ``FAIXAS_RATIO`` (o teto da faixa anterior). Para linhas de
    referência em gráfico — nunca reescrever o corte no template."""
    anterior = 0.0
    for limite, label in FAIXAS_RATIO:
        if label == faixa:
            return anterior
        anterior = limite
    raise KeyError(faixa)


def faixa_ratio(ratio: float) -> str:
    """Devolve a faixa semântica do ratio (5 níveis, cores do painel).

    - 0.0–0.5  : critico       (vermelho)
    - 0.5–1.0  : fraco         (laranja)
    - 1.0–2.0  : atencao       (amarelo)
    - 2.0–5.0  : bom           (verde claro)
    - ≥ 5.0    : excelente     (verde escuro)
    """
    for limite, label in FAIXAS_RATIO:
        if ratio < limite:
            return label
    return FAIXAS_RATIO[-1][1]  # inalcançável: o último limite é inf


def ratios_por_pilar(agg: Dict[str, Dict[str, Any]]) -> Dict[str, float]:
    """Ratio P/D agregado por pilar, só para os pilares COM volume (prom+det>0).

    Volume = prom+det (não ``total``): pilar só com conversíveis/inativos não tem
    sinal P/D — ``calcular_ratio(0,0)`` daria 0.0 e o faria falso-crítico. ``agg`` =
    ``{subpilar: {prom, det, …}}`` (saída de ``agregar_subpilares``)."""
    por: Dict[str, Dict[str, int]] = {}
    for sub, d in agg.items():
        p = PILAR_DE_SUBPILAR.get(sub)
        if not p:
            continue
        x = por.setdefault(p, {"prom": 0, "det": 0})
        x["prom"] += d["prom"]
        x["det"] += d["det"]
    return {
        p: calcular_ratio(x["prom"], x["det"]) for p, x in por.items() if (x["prom"] + x["det"]) > 0
    }


def subpilares_criticos(agg: Dict[str, Dict[str, Any]], piso=None) -> List[str]:
    """Grão SUBPILAR, régua canônica: subpilares em CRÍTICO (``ratio`` abaixo do teto da
    faixa crítica de ``FAIXAS_RATIO``) com volume (``total``) ≥ ``piso``, em ordem canônica.

    Fonte ÚNICA do predicado "subpilar crítico que sustenta veredito" — a eleição do
    gargalo (``gargalo_sequencial``) e a ferida interna (``pilares_com_ferida_interna``)
    delegam a ESTA função; duas cópias divergiriam em silêncio (§7).

    ``piso`` default = ``VOLUME_CONFIANCA_ALTA`` (30), o piso de confiança que o sistema já
    usa no grão subpilar — não número novo. Subpilar sem sinal P/D (prom+det=0) não conta:
    ``calcular_ratio(0,0)`` daria 0.0 e o faria falso-crítico."""
    if piso is None:
        from src.api.engajamento import VOLUME_CONFIANCA_ALTA

        piso = VOLUME_CONFIANCA_ALTA
    return [
        sub
        for sub in SUBPILARES_ORDEM
        if sub in agg
        and tem_sinal_pd(agg[sub]["prom"], agg[sub]["det"])
        and agg[sub]["ratio"] < RATIO_CRITICO
        and agg[sub]["total"] >= piso
    ]


def gargalo_detalhe(agg: Dict[str, Dict[str, Any]], piso=None) -> Optional[Dict[str, Any]]:
    """Gargalo do Lastro com o MOTIVO da eleição — regra SEQUENCIAL (definição de método).

    A jornada P→D→Pa→A trava no primeiro elo QUEBRADO. Duas camadas:

    1. QUEBRA CRÍTICA — soma do pilar crítica (``ratio < 0,5``) com volume do PILAR ≥ ``piso``,
       OU subpilar crítico com volume ≥ ``piso`` (``subpilares_criticos``). Ganha o primeiro
       na ordem canônica: um pilar anterior quebrado pela soma vence um posterior quebrado por
       subpilar, porque o pilar inicial travado puxa os seguintes;
    2. senão, primeiro pilar FRACO pela soma — ``0,5 ≤ ratio < 1,0`` — com volume do pilar ≥
       ``piso``. Soma sem base não elege (25/11): o pilar de 15 manifestações não aponta por
       onde começar;
    3. senão, ``None`` — nada quebrado, não há gargalo.

    Retorna ``{pilar, motivo, subpilares, eleitor}``. ``motivo``: ``"soma_critica"`` (a
    soma do pilar já é crítica), ``"subpilar_critico"`` (a soma NÃO é crítica — às vezes
    nem fraca — e quem quebra o pilar é subpilar crítico ≥ piso) ou ``"soma_fraca"``.
    ``subpilares`` = os críticos ≥ piso DO pilar eleito (pode ser vazio na soma).

    ``eleitor`` (só no motivo ``"subpilar_critico"``; senão None) = o subpilar que explica a
    eleição — o de MENOR ratio entre os que elegeram (empate: mais detratores) —, como
    ``{subpilar, nome, ratio, det, prom, total}``. Quem imprime o ratio do gargalo usa ESTE
    número, com o nome dele: o ratio do PILAR pode ser bom (ex.: pilar 5,37 com um subpilar
    em 0,02) e não explica a eleição (opção 1, decisão de 29/out)."""
    ratios = ratios_por_pilar(agg)
    criticos_sub = subpilares_criticos(agg, piso)
    if piso is None:
        from src.api.engajamento import VOLUME_CONFIANCA_ALTA

        piso = VOLUME_CONFIANCA_ALTA
    # A SOMA do pilar só elege com base: volume do pilar ≥ piso (25/11/2026). Antes não tinha
    # piso — a E27 tinha gargalo em Precisão eleito sobre 15 manifestações com Parceria em 906.
    vol: Dict[str, int] = {}
    for sub, a in agg.items():
        p_ = PILAR_DE_SUBPILAR.get(sub)
        vol[p_] = vol.get(p_, 0) + (a.get("total") or 0)
    for p in PILARES_ORDEM:
        subs = [s for s in criticos_sub if PILAR_DE_SUBPILAR.get(s) == p]
        if p in ratios and ratios[p] < RATIO_CRITICO and vol.get(p, 0) >= piso:
            return {"pilar": p, "motivo": "soma_critica", "subpilares": subs, "eleitor": None}
        if subs:
            e = min(subs, key=lambda s: (agg[s]["ratio"], -agg[s]["det"]))
            eleitor = {
                "subpilar": e,
                "nome": NOME_SUBPILAR.get(e, e),
                "ratio": agg[e]["ratio"],
                "det": agg[e]["det"],
                "prom": agg[e]["prom"],
                "total": agg[e]["total"],
            }
            return {
                "pilar": p,
                "motivo": "subpilar_critico",
                "subpilares": subs,
                "eleitor": eleitor,
            }
    for p in PILARES_ORDEM:
        if p in ratios and ratios[p] < RATIO_EMPATE and vol.get(p, 0) >= piso:
            return {"pilar": p, "motivo": "soma_fraca", "subpilares": [], "eleitor": None}
    return None


def gargalo_travado_por(
    agg: Dict[str, Dict[str, Any]], detalhe: Optional[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """Os subpilares que travam o pilar-gargalo quando ele foi eleito POR SUBPILAR, em ordem
    canônica, como ``[{subpilar, nome, ratio, det}]``. ``[]`` quando eleito pela soma (ou sem
    gargalo). Fonte única da linha "travado por" — tela (Mapa de Lastro) e impressos
    (``montar_lastro``) delegam aqui."""
    if not detalhe or detalhe.get("motivo") != "subpilar_critico":
        return []
    return [
        {
            "subpilar": x,
            "nome": NOME_SUBPILAR.get(x, x),
            "ratio": agg[x]["ratio"],
            "det": agg[x]["det"],
            "prom": agg[x]["prom"],
            "total": agg[x]["total"],
        }
        for x in detalhe["subpilares"]
    ]


def gargalo_sequencial(agg: Dict[str, Dict[str, Any]], piso=None) -> Optional[str]:
    """Pilar-gargalo do Lastro (código) — só o pilar de ``gargalo_detalhe``, que tem a
    regra e o motivo. Substituiu a regra ANTIGA de "menor ratio" (posicional-agnóstica) e,
    depois, a regra só-pela-soma, que deixava sem gargalo empresa com pilar bom pela soma
    e subpilar crítico de volume alto dentro (probe de 29/out: BH Airport e Unimed
    Circuito sem gargalo; Club Med trocava de pilar)."""
    d = gargalo_detalhe(agg, piso)
    return d["pilar"] if d else None


def abaixo_do_empate(ratio) -> bool:
    """Régua canônica do grão subpilar, SEM recorte de pilar: o subpilar está abaixo do
    empate (``ratio < RATIO_EMPATE`` = detratores mandam)? Fonte ÚNICA do ``faixa in
    ("critico", "fraco")`` que estava espalhado (priorização dos impressos, mapa de
    perguntas, escopo de pesquisa) — compara o NÚMERO, não o rótulo, que é só a tradução.
    ``None`` (célula muda, sem sinal P/D) → False."""
    return ratio is not None and ratio < RATIO_EMPATE


def grupo_sequencia(d: Optional[Dict[str, Any]], piso=None) -> int:
    """Grupo do subpilar na ordem de ação: 0 = travando (``abaixo_do_empate``) com volume
    ≥ ``piso``; 1 = travando com volume abaixo do piso; 2 = o resto. Volume baixo REBAIXA,
    não corta (decisão de 30/out: marcar, não cortar). ``piso`` default =
    ``VOLUME_CONFIANCA_ALTA`` (30), o mesmo de ``subpilares_criticos`` (régua do gargalo)."""
    d = d or {}
    if not abaixo_do_empate(d.get("ratio")):
        return 2
    if piso is None:
        from src.api.engajamento import VOLUME_CONFIANCA_ALTA

        piso = VOLUME_CONFIANCA_ALTA
    return 0 if (d.get("total") or 0) >= piso else 1


def chave_sequencia(sub: str, agg: Dict[str, Dict[str, Any]], piso=None) -> tuple:
    """Chave ÚNICA de "o que fazer primeiro": (grupo, posição do pilar no Lastro, ratio).
    Dois usos, nenhuma cópia: a Sequência de ação dos impressos (filtro do empate + corte,
    ``sequencia_de_acao``) e o Top por perspectiva das sugestões (os 12, sem filtro).
    Ratio ``None`` vai para o fim do pilar. NÃO é a régua do gargalo (``gargalo_detalhe``)."""
    d = agg.get(sub) or {}
    ratio = d.get("ratio")
    return (
        grupo_sequencia(d, piso),
        PILARES_ORDEM.index(PILAR_DE_SUBPILAR[sub]) if sub in PILAR_DE_SUBPILAR else 99,
        ratio if ratio is not None else float("inf"),
    )


def sequencia_de_acao(
    agg: Dict[str, Dict[str, Any]], limite: int = 5, piso=None
) -> Tuple[List[str], Dict[int, int]]:
    """Sequência de ação dos impressos: só quem trava (``abaixo_do_empate``), na ordem de
    ``chave_sequencia``, cortada em ``limite``. Devolve (subpilares, fora) — ``fora`` conta
    por grupo (0/1) os travados que o corte deixou de fora, para o impresso declarar."""
    travados = sorted(
        (sub for sub in agg if abaixo_do_empate(agg[sub].get("ratio"))),
        key=lambda sub: chave_sequencia(sub, agg, piso),
    )
    fora: Dict[int, int] = {}
    for sub in travados[limite:]:
        g = grupo_sequencia(agg[sub], piso)
        fora[g] = fora.get(g, 0) + 1
    return travados[:limite], fora


def regua_sequencia() -> Dict[str, Any]:
    """Números da legenda da Sequência de ação, lidos das constantes — a copy não
    reescreve limiar (empate, ordem dos pilares). O piso de volume decide a ordem por
    dentro e não aparece escrito para o cliente (decisão de 30/out)."""
    return {
        "empate": RATIO_EMPATE,
        "pilares": [NOME_PILAR[p] for p in PILARES_ORDEM],
    }


def eh_elo_travado(subpilar: str, gargalo_pilar, ratio) -> bool:
    """Grão SUBPILAR (régua canônica): este subpilar é o elo TRAVADO? Pertence ao
    pilar-gargalo E está abaixo do empate (``ratio < RATIO_EMPATE``). Um caller por
    superfície — ``_rung`` do Parecer e o Confronto Visual dos impressos delegam a ESTA
    função; NUNCA marcar "todo subpilar do pilar-gargalo" (isso marca subpilar saudável).
    §7: não muda a seleção do pilar (``gargalo_sequencial``), só decide a marca no grão de baixo.

    Compara o NÚMERO (ratio), não o rótulo de faixa: a régua do método é ``ratio < 1,0``; a
    faixa (critico/fraco) é só a TRADUÇÃO dela. Comparar rótulo mentiria em silêncio se uma
    faixa fosse renomeada ou nascesse uma nova abaixo do empate — o flag sumiria sem quebrar
    nada. ``ratio is None`` (célula muda, sem sinal P/D) → não é elo travado.

    Se NENHUM subpilar do pilar-gargalo é elo travado (todos ≥1,0), ninguém recebe marca e o
    pilar trava pelo agregado — matematicamente inalcançável (soma<1 ⟹ ∃ sub<1), mas a marca
    de PILAR (tabela de Lastro/cards) já declara o pilar de qualquer forma."""
    return (
        gargalo_pilar is not None
        and PILAR_DE_SUBPILAR.get(subpilar) == gargalo_pilar
        and abaixo_do_empate(ratio)
    )


def ferida_de_agg(agg: Dict[str, Dict[str, Any]], piso=None) -> Optional[Dict[str, Any]]:
    """A FERIDA: entre os subpilares abaixo do empate (``abaixo_do_empate``, razão < 1,0 —
    mais gente criticando que elogiando) com volume ≥ ``piso``, o de MAIS detratores. Régua
    canônica (grão subpilar) — o Parecer, a leitura no topo e a aba Perguntas delegam a ESTA
    função, sem 2ª cópia. É a valência do PESO (onde mais dói), DISTINTA do elo travado (o que
    trava primeiro na sequência): os dois eixos nascem do mesmo ``agg`` e são seleções
    diferentes (contagem × gargalo sequencial em 0,5), reconciliadas pela leitura.

    Antes (até 25/11/2026) era o subpilar de mais detratores SEM filtro: volume alto elegia
    posição de faixa excelente (1.406 promotores × 106 detratores) como ferida.

    Empate, determinístico: mais detratores, depois menor razão, depois a ordem do Lastro — o
    ``agg`` vem de um GROUP BY sem ORDER BY, e ``max()`` devolvia o primeiro que achasse.

    Nenhum subpilar qualifica → None: a empresa NÃO tem ferida, e quem consome declara isso em
    vez de eleger a menos ruim. ``piso`` default = ``VOLUME_CONFIANCA_ALTA`` (30), o do gargalo.

    ⚠️ A ferida é CONTAGEM, então se move com a cobertura de fontes (ligar o Reclame Aqui traz
    volume e razão pior em tudo). Não se compara entre empresas, nem na mesma empresa se o
    conjunto de fontes mudou no meio.

    Retorna ``{subpilar, nome, det, total, det_pct}``."""
    if not agg:
        return None
    if piso is None:
        from src.api.engajamento import VOLUME_CONFIANCA_ALTA

        piso = VOLUME_CONFIANCA_ALTA
    elegiveis = [
        sub
        for sub, a in agg.items()
        if tem_sinal_pd(a.get("prom", 0), a.get("det", 0))
        and abaixo_do_empate(a.get("ratio"))
        and (a.get("total") or 0) >= piso
        and a.get("det")
    ]
    if not elegiveis:
        return None
    ordem = {sub: i for i, sub in enumerate(SUBPILARES_ORDEM)}
    fer_sub = min(
        elegiveis, key=lambda k: (-agg[k]["det"], agg[k]["ratio"], ordem.get(k, len(ordem)))
    )
    fa = agg[fer_sub]
    return {
        "subpilar": fer_sub,
        "nome": NOME_SUBPILAR.get(fer_sub, fer_sub),
        "det": fa["det"],
        "total": fa["total"],
        "det_pct": round(100 * fa["det"] / fa["total"]) if fa["total"] else 0,
    }


def posicoes_no_negativo(agg: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Posições abaixo do empate (``abaixo_do_empate``), em QUALQUER volume, na ordem do Lastro.
    Sem ferida, é aqui que o dano está — repartido, nenhuma com volume para ser apontada. Fonte
    única do Parecer (dano espalhado) e da aba Perguntas (âncora do estado 2)."""
    return [
        {
            "subpilar": sub,
            "nome": NOME_SUBPILAR.get(sub, sub),
            "ratio": agg[sub]["ratio"],
            "total": agg[sub]["total"],
        }
        for sub in SUBPILARES_ORDEM
        if sub in (agg or {})
        and tem_sinal_pd(agg[sub]["prom"], agg[sub]["det"])
        and abaixo_do_empate(agg[sub]["ratio"])
    ]


def posicao_mais_fina(agg: Dict[str, Dict[str, Any]], piso=None) -> Optional[Dict[str, Any]]:
    """Âncora da aba Perguntas quando a empresa NÃO tem ferida e NENHUMA posição está abaixo do
    empate (com dano repartido, a âncora são as posições no negativo — ``posicoes_no_negativo``):
    a posição de MENOR razão com volume ≥ ``piso`` — onde a relação pode subir, não o que quebrou.
    Empate pela ordem do Lastro. Nenhuma posição com base → None: é também o teste de "a
    empresa tem base" (a aba declara que não há e segue a ordem do Lastro). Não cai para
    posição abaixo do piso: entre 3 e 5 manifestações a menor razão é sorteio. Retorna
    ``{subpilar, nome, ratio, total}``."""
    if piso is None:
        from src.api.engajamento import VOLUME_CONFIANCA_ALTA

        piso = VOLUME_CONFIANCA_ALTA
    com_base = [
        sub
        for sub, a in (agg or {}).items()
        if tem_sinal_pd(a.get("prom", 0), a.get("det", 0))
        and a.get("ratio") is not None
        and (a.get("total") or 0) >= piso
    ]
    if not com_base:
        return None
    ordem = {sub: i for i, sub in enumerate(SUBPILARES_ORDEM)}
    sub = min(com_base, key=lambda k: (agg[k]["ratio"], ordem.get(k, len(ordem))))
    return {
        "subpilar": sub,
        "nome": NOME_SUBPILAR.get(sub, sub),
        "ratio": agg[sub]["ratio"],
        "total": agg[sub]["total"],
    }


def criticos_sob_piso(agg: Dict[str, Dict[str, Any]], piso=None) -> List[Dict[str, Any]]:
    """Sinal crítico que a base fina impede de eleger: subpilar em CRÍTICO (razão abaixo do
    teto da faixa crítica, a régua de ``subpilares_criticos``) com volume ABAIXO de ``piso``.
    Marcar, não cortar (decisão de 29/out): quem imprime nomeia a posição com razão e volume e
    diz que não é eleita porque a base é fina. Ordem: menor razão, depois a do Lastro."""
    if piso is None:
        from src.api.engajamento import VOLUME_CONFIANCA_ALTA

        piso = VOLUME_CONFIANCA_ALTA
    out = [
        {
            "subpilar": sub,
            "nome": NOME_SUBPILAR.get(sub, sub),
            "ratio": agg[sub]["ratio"],
            "total": agg[sub]["total"],
        }
        for sub in SUBPILARES_ORDEM
        if sub in (agg or {})
        and tem_sinal_pd(agg[sub]["prom"], agg[sub]["det"])
        and agg[sub]["ratio"] < RATIO_CRITICO
        and agg[sub]["total"] < piso
    ]
    return sorted(out, key=lambda c: c["ratio"])  # sorted é estável: empate fica na do Lastro


def pilares_com_ferida_interna(agg: Dict[str, Dict[str, Any]], piso=None) -> Dict[str, Any]:
    """Par do ``ratios_por_pilar``: onde a SOMA do pilar esconde um subpilar crítico.

    Um pilar que aparenta OK pela soma (ratio ≥ 1,0) mas carrega, por dentro, subpilar em
    CRÍTICO com volume ≥ ``piso`` — predicado de ``subpilares_criticos`` (fonte única, a
    MESMA que elege o gargalo). Retorna ``{pilar: [{subpilar, ratio, det, total}]}`` em
    ordem canônica; pilares sem ferida interna ficam de fora.

    ``piso`` default = ``VOLUME_CONFIANCA_ALTA`` (30). Subpilar ABAIXO do piso NÃO gera
    declaração e NÃO vira "saudável": apenas não sustenta veredito.

    Isto DECLARA o que a soma oculta; não altera a faixa do pilar. Desde que o subpilar
    crítico ≥ piso também quebra o pilar no ``gargalo_detalhe``, todo pilar daqui é
    candidato a gargalo: ou É o gargalo (motivo ``subpilar_critico``), ou vem DEPOIS de um
    pilar anterior já quebrado. Logo, gargalo None ⟹ nenhuma ferida interna."""
    rp = ratios_por_pilar(agg)
    criticos = subpilares_criticos(agg, piso)
    out: Dict[str, Any] = {}
    for p in PILARES_ORDEM:
        if rp.get(p, 0.0) < RATIO_EMPATE:
            continue  # pilar não aparenta OK — o próprio pilar/gargalo já sinaliza
        feridas = [
            {
                "subpilar": sub,
                "ratio": agg[sub]["ratio"],
                "det": agg[sub]["det"],
                "prom": agg[sub]["prom"],
                "total": agg[sub]["total"],
            }
            for sub in criticos
            if PILAR_DE_SUBPILAR.get(sub) == p
        ]
        if feridas:
            out[p] = feridas
    return out


# ── Métricas consolidadas (Manual Cap. 4) ─────────────────────────────


def _normalizar_indice(base: float) -> float:
    """Normaliza o ratio-base (0–9.99) para a escala 0-10 do Índice Geral, ANCORADA na
    régua de ratio do Manual v8 — por partes, não linear: ratio 1,0 (empate) → 5 (piso
    'atenção'), 2,0 ('bom') → 7 (piso 'saudável'), 5,0 ('excelente') → 10. Assim as faixas
    do índice (≥7/5-7/<5) concordam com a régua de ratio dos pilares. Substitui o ×2 do
    hotfix, que punha ratio 'bom' (2,0) em índice 4,0 = 'crítico' (choque com a régua)."""
    if base <= 0.5:
        return round(base * 5.0, 2)  # 0,5 → 2,5
    if base <= 1.0:
        return round(2.5 + (base - 0.5) * 5.0, 2)  # 1,0 → 5,0 (piso atenção = empate)
    if base <= 2.0:
        return round(5.0 + (base - 1.0) * 2.0, 2)  # 2,0 → 7,0 (piso saudável = 'bom')
    if base <= 5.0:
        return round(7.0 + (base - 2.0), 2)  # 5,0 → 10 (excelente)
    return 10.0


def _base_indice(matriz_subpilares, pilares=None):
    """``(base, ratio_pior_pilar, ratio_medio_ponderado)`` — fonte única do cálculo.
    ``base = min(pior, média)`` (elo mais fraco). ``pior`` = None quando não há pilar
    mensurável (sem volume) → base 0.0. Usado por ``calcular_indice_geral`` e pelo flag
    ``indice_governado_pelo_pior`` (sem duplicar a extração)."""
    total_volume = sum(c.get("total", 0) for c in matriz_subpilares)
    if total_volume == 0:
        return (0.0, None, 0.0)
    soma = sum(c.get("ratio", 0.0) * c.get("total", 0) for c in matriz_subpilares)
    media = soma / total_volume
    # Ratio do pior pilar — só pilares com volume > 0.
    if pilares is not None:
        ratios = [p["ratio"] for p in pilares if p.get("total", 0) > 0]
    else:  # agrega da matriz por prefixo do código (P/D/Pa/A)
        agg: Dict[str, Dict[str, int]] = {}
        for c in matriz_subpilares:
            p_code = PILAR_DE_SUBPILAR.get(c.get("subpilar", ""))
            if p_code is None:
                continue
            d = agg.setdefault(p_code, {"promotor": 0, "detrator": 0, "total": 0})
            d["promotor"] += c.get("promotor", 0)
            d["detrator"] += c.get("detrator", 0)
            d["total"] += c.get("total", 0)
        ratios = [
            calcular_ratio(d["promotor"], d["detrator"]) for d in agg.values() if d["total"] > 0
        ]
    if not ratios:
        return (0.0, None, media)
    pior = min(ratios)
    return (min(pior, media), pior, media)


def calcular_indice_geral(
    matriz_subpilares: List[Dict[str, Any]],
    pilares: Optional[List[Dict[str, Any]]] = None,
) -> float:
    """Índice Geral (escala 0-10) — Manual v8 (Índice Geral).

    Fórmula:
        base   = min(ratio_pior_pilar, ratio_medio_ponderado)   # elo mais fraco
        indice = _normalizar_indice(base)                        # régua de ratio → 0-10

    O ``min`` (elo mais fraco) impede que um pilar saturado (Pa1 9.99, alto volume)
    mascare um pilar crítico via média — masking que é a MAIORIA da base, não caso raro
    do BH Airport. A normalização é ancorada na régua de ratio (1,0→5, 2,0→7, 5,0→10)
    para as faixas do índice (≥7/5-7/<5) concordarem com a régua dos pilares: ratio 'bom'
    (2,0) → 'saudável', não 'crítico' (o ×2 antigo o punha em índice 4,0). Manual v8.

    Args:
        matriz_subpilares: lista de dicts {ratio, total} por subpilar
            (12 entradas). Usado pra calcular o ratio médio ponderado.
        pilares: lista de 4 dicts {pilar, ratio, total} por pilar
            (P/D/Pa/A). Usado pra extrair o ratio do pior pilar.
            Quando None, calcula da matriz agregando por prefixo.

    Returns:
        0.0 quando não há volume.
    """
    base, _, _ = _base_indice(matriz_subpilares, pilares)
    return _normalizar_indice(base)


def indice_governado_pelo_pior(matriz_subpilares, pilares=None) -> bool:
    """True quando o PIOR PILAR (não a média) define o índice — o ``min`` pegou o pior
    pilar (pior ≤ média) e há pilar mensurável. Alimenta a nota do card ('Aqui, {pilar}
    é o teto') sem o template recomputar o índice (que agora é normalização por partes,
    não ``ratio×2``)."""
    _, pior, media = _base_indice(matriz_subpilares, pilares)
    return pior is not None and pior <= media


def faixa_indice_geral(indice: float) -> str:
    """Faixa do Índice Geral (Manual Cap. 4): ≥7 saudavel, 5-7 atencao, <5 critico."""
    if indice >= 7.0:
        return "saudavel"
    if indice >= 5.0:
        return "atencao"
    return "critico"


def indice_pdpa(pilares, codigos=None):
    """Índice PDPA (0-100) + volume classificado do recorte — a relação em um número.

    ``(promotores + conversíveis·0,5) / (prom+conv+det) · 100``. O conversível conta
    metade (relação incompleta, não ausência); o detrator fica no denominador. O
    denominador é ``prom+conv+det`` explícito → inativo e sem_lastro ficam fora
    (sem_lastro não entra em nenhum dos 4 pilares). ``codigos=None`` → Índice PDPA
    (todos); ``{"P","D"}`` → Base; ``{"Pa","A"}`` → Topo. Retorna ``(None, 0)`` sem
    volume classificado no recorte. Manual Cap. 4 (Índice PDPA)."""
    sel = [p for p in pilares if codigos is None or p["pilar"] in codigos]
    num = sum(p["promotor"] + p["conversivel"] * 0.5 for p in sel)
    den = sum(p["promotor"] + p["conversivel"] + p["detrator"] for p in sel)
    return (round(num / den * 100, 1), int(den)) if den else (None, 0)


# Horizonte de LEITURA da Previsibilidade: os N meses mais recentes. Ela mede a
# consistência da operação ATUAL — série de década lia deriva secular como
# instabilidade (Club Med Brasil: 42→68 ao passar de 115 meses para 12). 12 é o
# mínimo defensável: >=1 ciclo sazonal, e o piso de 3 meses deixa margem. Não é o
# número da COLETA (15m) nem da RETENÇÃO (18m) — é horizonte de leitura próprio.
# Ordenação por mês DESC, pega os N mais recentes: determinístico (senão o descarte
# seria arbitrário e a nota oscilaria entre execuções sobre o MESMO dado).
JANELA_PREVISIBILIDADE_MESES = 12


def calcular_previsibilidade(
    empresa_id: int,
    s,
    base_query_args: Dict[str, Any],
) -> Optional[float]:
    """Previsibilidade (escala 0-100) conforme Manual Cap. 4: ``1 − CV`` dos ratios,
    homogeneidade entre lojas e no tempo.

    Realinhada 2026-08-08 (dispersão pura): removidos 3 desvios não-Manual que
    vieram da cópia atacadão do v2 no hotfix 99011d4 — (1) o termo
    ``pct_conversíveis·0,3`` (aproveitamento de dado, não dispersão), (2) o fator
    ``/2`` em ``min(CV/2,1)`` (escala inventada, o ``×2`` do Índice de novo), (3) o
    eixo não-medido virava "1" fantasma. Fórmula agora:

        eixo_lojas = 1 − min(CV(ratios_locais), 1)   # >= 2 lojas c/ >= 5 verb
        eixo_tempo = 1 − min(CV(ratios_meses), 1)    # >= 3 meses c/ >= 3 verb
        score = média dos eixos COM BASE × 100       # eixo sem base sai da conta

    Sem nenhum eixo com base → ``None`` (não há default). Filtros do painel
    aplicados (agrupamento, local, fonte, período).

    ``sem_lastro`` (=inativo) fica FORA dos dois eixos (2026-08-10): já não entrava
    no ratio (prom/det), mas inflava o piso (>=5 lojas / >=3 meses), deixando lojas
    de puro ruído qualificarem a dispersão. Efeito depende de como o ruído se
    distribui, não de quanto existe — concentrado (poucas lojas) distorce; espalhado
    não. NULL (pendente) segue contando o piso.

    Janela de leitura (2026-08-11): os **12 meses mais recentes** nos DOIS eixos
    (``JANELA_PREVISIBILIDADE_MESES``). Mede a operação atual, não a década — série longa
    lia deriva secular como instabilidade. Corte determinístico (mês DESC, N mais recentes).
    """
    import statistics
    from datetime import datetime

    # 0. Janela de 12 meses (horizonte de leitura). Determina os N meses mais recentes
    #    COM dado (ordem DESC), âncora no próprio dado (imune à pausa de coleta), e corta
    #    AMBOS os eixos no início do mais antigo deles — média de horizontes diferentes
    #    não significaria nada. NULL sem data já não entra no eixo tempo.
    mes_expr = fmt_ano_mes(Verbatim.data_criacao_original)
    q_meses_distintos = (
        s.query(mes_expr)
        .filter(Verbatim.empresa_id == empresa_id)
        .filter(Verbatim.data_criacao_original.isnot(None))
        .filter(func.coalesce(Verbatim.subpilar, "") != "sem_lastro")
        .group_by(mes_expr)
    )
    meses_recentes = sorted(
        (
            m
            for (m,) in _apply_query_args(q_meses_distintos, empresa_id, s, base_query_args).all()
            if m
        ),
        reverse=True,
    )[:JANELA_PREVISIBILIDADE_MESES]
    corte_janela = None
    if meses_recentes:
        _ano, _mes = min(meses_recentes).split("-")
        corte_janela = datetime(int(_ano), int(_mes), 1)

    # 1. Ratios por local (lojas) — usa só locais com >= 5 verbatins
    #    sem_lastro (=inativo) NÃO entra: já está fora do ratio (prom/det), e deixá-lo
    #    inflar o piso >= 5 faz lojas de puro ruído qualificarem a dispersão. Regra
    #    "sem_lastro não entra em conta". NULL (pendente de classificação) fica.
    q_locais = (
        s.query(
            Verbatim.local_id,
            Verbatim.tipo,
            func.count(Verbatim.id),
        )
        .filter(Verbatim.empresa_id == empresa_id)
        .filter(Verbatim.local_id.isnot(None))
        .filter(func.coalesce(Verbatim.subpilar, "") != "sem_lastro")
        .group_by(Verbatim.local_id, Verbatim.tipo)
    )
    if corte_janela is not None:
        q_locais = q_locais.filter(Verbatim.data_criacao_original >= corte_janela)
    rows_locais = _apply_query_args(q_locais, empresa_id, s, base_query_args).all()
    por_local: Dict[int, Dict[str, int]] = {}
    for lid, tipo, qtd in rows_locais:
        d = por_local.setdefault(lid, {"promotor": 0, "detrator": 0, "total": 0})
        d["total"] += qtd
        if tipo in d:
            d[tipo] += qtd
    ratios_locais = [
        calcular_ratio(d["promotor"], d["detrator"]) for d in por_local.values() if d["total"] >= 5
    ]

    # 2. Ratios por mês — usa só meses com >= 3 verbatins (sem_lastro fora do piso, idem eixo 1);
    #    janelado nos 12 mais recentes (mesmo corte do eixo lojas).
    q_meses = (
        s.query(mes_expr.label("mes"), Verbatim.tipo, func.count(Verbatim.id))
        .filter(Verbatim.empresa_id == empresa_id)
        .filter(Verbatim.data_criacao_original.isnot(None))
        .filter(func.coalesce(Verbatim.subpilar, "") != "sem_lastro")
        .group_by(mes_expr, Verbatim.tipo)
    )
    if corte_janela is not None:
        q_meses = q_meses.filter(Verbatim.data_criacao_original >= corte_janela)
    rows_meses = _apply_query_args(q_meses, empresa_id, s, base_query_args).all()
    por_mes: Dict[str, Dict[str, int]] = {}
    for mes, tipo, qtd in rows_meses:
        d = por_mes.setdefault(mes, {"promotor": 0, "detrator": 0, "total": 0})
        d["total"] += qtd
        if tipo in d:
            d[tipo] += qtd
    ratios_meses = [
        calcular_ratio(d["promotor"], d["detrator"]) for d in por_mes.values() if d["total"] >= 3
    ]

    # 3. Um eixo por dispersão medível: 1 − min(CV, 1). Eixo sem base fica de fora
    # (não vira 1 fantasma) — renormalização automática pela média dos eixos com base.
    eixos = []
    if len(ratios_locais) >= 2:
        cv = statistics.stdev(ratios_locais) / max(statistics.mean(ratios_locais), 0.01)
        eixos.append(1.0 - min(cv, 1.0))
    if len(ratios_meses) >= 3:
        cv = statistics.stdev(ratios_meses) / max(statistics.mean(ratios_meses), 0.01)
        eixos.append(1.0 - min(cv, 1.0))

    # 4. Média dos eixos com base; sem nenhum eixo medível → None (não há default).
    if not eixos:
        return None
    score = (sum(eixos) / len(eixos)) * 100
    return round(max(0.0, min(100.0, score)), 1)


def _apply_query_args(q, empresa_id: int, s, base_query_args: Dict[str, Any]):
    """Reaplica os filtros painel numa query base (uso interno de
    calcular_previsibilidade e calcular_concentracao_detratores)."""
    if base_query_args.get("agrupamento_id"):
        try:
            ag_id = int(base_query_args["agrupamento_id"])
            locais_do_ag = [
                lid
                for (lid,) in s.query(Local.id)
                .filter_by(empresa_id=empresa_id, agrupamento_id=ag_id)
                .all()
            ]
            q = q.filter(Verbatim.local_id.in_(locais_do_ag or [-1]))
        except (ValueError, TypeError):
            pass
    if base_query_args.get("local_id"):
        try:
            q = q.filter(Verbatim.local_id == int(base_query_args["local_id"]))
        except (ValueError, TypeError):
            pass
    if base_query_args.get("fonte_id"):
        try:
            q = q.filter(Verbatim.fonte_id == int(base_query_args["fonte_id"]))
        except (ValueError, TypeError):
            pass
    if base_query_args.get("data_inicio_periodo"):
        q = q.filter(Verbatim.data_criacao_original >= base_query_args["data_inicio_periodo"])
    return q


# Horizonte de LEITURA da Concentração e do Gini: os N meses mais recentes. Ambos
# respondem "onde intervir AGORA" (decisão de alocação recorrente), não posição
# estrutural — all-time diluía a dor recente (Localiza: 54%→64% top-5 ao janelar; a
# dor recente é MAIS concentrada). 6m = mesma família dos temas ("o que está vivo
# agora"). Cross-sectional (compara lojas entre si), não precisa de série longa. Corte
# = MAX(data_criacao)−6m por empresa (imune à pausa de coleta). Ver [[project_horizontes]].
JANELA_CONCENTRACAO_MESES = 6


def _corte_janela_meses(empresa_id: int, s, meses: int) -> Optional[datetime]:
    """Início da janela de ``meses`` ancorada no dado mais recente da empresa:
    ``MAX(data_criacao_original) − meses`` (não em "hoje" — imune à pausa de coleta).
    ``None`` se a empresa não tem dado datado (→ sem corte)."""
    maxd = (
        s.query(func.max(Verbatim.data_criacao_original))
        .filter(Verbatim.empresa_id == empresa_id)
        .scalar()
    )
    return (maxd - timedelta(days=meses * 30)) if maxd is not None else None


def calcular_concentracao_detratores(
    empresa_id: int, s, base_query_args: Dict[str, Any]
) -> Optional[float]:
    """Concentração de Detratores (%) conforme Manual Cap. 4.

    Ranqueia locais ascendentemente por ratio (piores primeiro). Soma os
    detratores das 5 piores lojas e divide pelo total de detratores da
    empresa, em %.

    Devolve ``None`` se a empresa não tem locais suficientes para
    interpretação (>0 mas <5 locais com volume — métrica perde sentido).

    > 60% = cirúrgico (poucas lojas concentram o problema).
    < 30% = sistêmico (distribuído, processo central).
    """
    # Agrega por local: total de promotores e detratores em verbatins
    # da empresa (com filtros do painel ja aplicados via base_query).
    q = (
        s.query(
            Verbatim.local_id,
            Verbatim.tipo,
            func.count(Verbatim.id),
        )
        .filter(Verbatim.empresa_id == empresa_id)
        .filter(Verbatim.local_id.isnot(None))
        .group_by(Verbatim.local_id, Verbatim.tipo)
    )

    # Aplica filtros opcionais que vieram do request (mesma assinatura
    # de _aplicar_filtros, mas tem que ser inline aqui pra não duplicar)
    if base_query_args.get("agrupamento_id"):
        try:
            ag_id = int(base_query_args["agrupamento_id"])
            locais_do_ag = [
                lid
                for (lid,) in s.query(Local.id)
                .filter_by(empresa_id=empresa_id, agrupamento_id=ag_id)
                .all()
            ]
            q = q.filter(Verbatim.local_id.in_(locais_do_ag or [-1]))
        except (ValueError, TypeError):
            pass
    if base_query_args.get("local_id"):
        try:
            q = q.filter(Verbatim.local_id == int(base_query_args["local_id"]))
        except (ValueError, TypeError):
            pass
    if base_query_args.get("fonte_id"):
        try:
            q = q.filter(Verbatim.fonte_id == int(base_query_args["fonte_id"]))
        except (ValueError, TypeError):
            pass
    # Janela de leitura: período explícito do request vence; senão, default de 6 meses
    # ancorado no dado (MAX(data)−6m, imune à pausa). A Concentração passa a medir a dor
    # ATUAL, não a década — all-time diluía (ver JANELA_CONCENTRACAO_MESES).
    if base_query_args.get("data_inicio_periodo"):
        q = q.filter(Verbatim.data_criacao_original >= base_query_args["data_inicio_periodo"])
    else:
        corte = _corte_janela_meses(empresa_id, s, JANELA_CONCENTRACAO_MESES)
        if corte is not None:
            q = q.filter(Verbatim.data_criacao_original >= corte)

    rows = q.all()

    # Constrói (local_id → {promotor, detrator, total})
    por_local: Dict[int, Dict[str, int]] = {}
    for local_id, tipo, qtd in rows:
        d = por_local.setdefault(local_id, {"promotor": 0, "detrator": 0, "total": 0})
        d["total"] += qtd
        if tipo in d:
            d[tipo] += qtd

    # Filtro de volume mínimo (Manual: "ratio confiável precisa volume").
    # v2 usava >= 5; mesmo critério.
    LOCAL_VOLUME_MIN = 5
    locais_com_volume = [(lid, d) for lid, d in por_local.items() if d["total"] >= LOCAL_VOLUME_MIN]
    total_locais = len(locais_com_volume)
    total_detratores = sum(d["detrator"] for _, d in locais_com_volume)
    if total_locais < 5 or total_detratores == 0:
        return None

    # Ranqueia ascendentemente por ratio (piores primeiro)
    def _ratio(d: Dict[str, int]) -> float:
        return calcular_ratio(d["promotor"], d["detrator"])

    locais_com_volume.sort(key=lambda x: _ratio(x[1]))
    piores_5 = locais_com_volume[:5]
    detratores_top5 = sum(d["detrator"] for _, d in piores_5)
    return round(100.0 * detratores_top5 / total_detratores, 1)


def faixa_concentracao(pct: Optional[float]) -> str:
    """Faixa da Concentração de Detratores (Manual Cap. 4).

    - > 60%: cirurgico (intervenção em poucas lojas resolve)
    - 30-60%: misto
    - < 30%: sistemico (processo central precisa revisão)
    - None: indisponivel (< 5 locais com volume, ou zero detratores)
    """
    if pct is None:
        return "indisponivel"
    if pct > 60.0:
        return "cirurgico"
    if pct >= 30.0:
        return "misto"
    return "sistemico"


# ── Guards de LEITURA dos cards (T1/T2) — queries à parte, cálculo INTOCADO ──────
CONCENTRACAO_MIN_LOJAS_LEITURA = 10  # abaixo disto o top-5 é a maioria das lojas → trivial


def previsibilidade_medida(empresa_id: int, s, base_query_args: Dict[str, Any]) -> bool:
    """Há dispersão MEDÍVEL em ≥1 eixo? (≥2 lojas com ≥5 verbatins OU ≥3 meses com ≥3 —
    as MESMAS condições de calcular_previsibilidade:616,621). Distingue previsibilidade
    medida do default 70,0 (var_locais=var_temporal=0). NÃO toca o cálculo."""
    q_loc = (
        s.query(Verbatim.local_id, func.count(Verbatim.id))
        .filter(Verbatim.empresa_id == empresa_id, Verbatim.local_id.isnot(None))
        .group_by(Verbatim.local_id)
    )
    n_lojas = sum(
        1 for _, c in _apply_query_args(q_loc, empresa_id, s, base_query_args).all() if c >= 5
    )
    if n_lojas >= 2:
        return True
    mes_expr = fmt_ano_mes(Verbatim.data_criacao_original)
    q_mes = (
        s.query(mes_expr, func.count(Verbatim.id))
        .filter(Verbatim.empresa_id == empresa_id, Verbatim.data_criacao_original.isnot(None))
        .group_by(mes_expr)
    )
    n_meses = sum(
        1 for _, c in _apply_query_args(q_mes, empresa_id, s, base_query_args).all() if c >= 3
    )
    return n_meses >= 3


def concentracao_n_lojas(empresa_id: int, s, base_query_args: Dict[str, Any]) -> int:
    """Nº de lojas com ≥5 verbatins (mesma base/piso de calcular_concentracao_detratores:730).
    O cálculo só devolve o pct; esta contagem alimenta o guard T2 (top-5 trivial com poucas
    lojas). NÃO toca o cálculo."""
    q = (
        s.query(Verbatim.local_id, func.count(Verbatim.id))
        .filter(Verbatim.empresa_id == empresa_id, Verbatim.local_id.isnot(None))
        .group_by(Verbatim.local_id)
    )
    return sum(1 for _, c in _apply_query_args(q, empresa_id, s, base_query_args).all() if c >= 5)


# ── Texto descritivo do escopo (Bloco 5 hotfix UI) ────────────────────

# Mapa amigável de conector → nome legível para a descrição do escopo.
NOME_FONTE_AMIGAVEL = {
    "google": "Google Reviews",
    "google_news": "Google News",
    "tripadvisor": "TripAdvisor",
    "instagram": "Instagram",
    "facebook": "Facebook",
    "linkedin": "LinkedIn",
    "youtube": "YouTube",
    "tiktok": "TikTok",
    "appstore": "App Store / Play Store",
    "mercadolivre": "Mercado Livre",
    "website": "website",
    "glassdoor": "Glassdoor",
    "indeed": "Indeed",
    "excel_manual": "Excel manual",
}

# Labels amigáveis para período (mesmas chaves do _resolver_periodo).
PERIODO_LABEL = {
    "7d": "nos últimos 7 dias",
    "30d": "nos últimos 30 dias",
    "90d": "nos últimos 90 dias",
    "6m": "nos últimos 6 meses",
    "12m": "nos últimos 12 meses",
    "15m": "nos últimos 15 meses",
}


def descrever_escopo(
    empresa_nome: str,
    *,
    agrupamento_nome: Optional[str] = None,
    local_nome: Optional[str] = None,
    fonte_conector: Optional[str] = None,
    periodo: Optional[str] = None,
) -> str:
    """Compõe o sufixo descritivo dos filtros aplicados no painel.

    Regras:
    - Espacial: ``local`` sobrescreve ``agrupamento``; sem nada → "geral
      da {empresa_nome}".
    - Fonte: acrescenta "via {nome amigável}".
    - Período: acrescenta "nos últimos N".

    Exemplos::

        descrever_escopo("BH Airport")
        # → "geral da BH Airport"

        descrever_escopo("BH Airport", agrupamento_nome="Aeroporto")
        # → "no agrupamento Aeroporto"

        descrever_escopo("BH Airport", local_nome="Terminal Confins",
                         fonte_conector="google", periodo="7d")
        # → "em Terminal Confins via Google Reviews nos últimos 7 dias"
    """
    partes = []
    if local_nome:
        partes.append(f"em {local_nome}")
    elif agrupamento_nome:
        partes.append(f"no agrupamento {agrupamento_nome}")
    else:
        partes.append(f"geral da {empresa_nome}")

    if fonte_conector:
        nome = NOME_FONTE_AMIGAVEL.get(fonte_conector, fonte_conector)
        partes.append(f"via {nome}")

    if periodo:
        lbl = PERIODO_LABEL.get(periodo)
        if lbl:
            partes.append(lbl)

    return " ".join(partes)


# ── Filtros (subset dos da listagem de verbatins) ─────────────────────


def _resolver_periodo(periodo: str) -> Optional[datetime]:
    """``7d``/``30d``/``90d``/``6m``/``12m``/``15m`` → datetime início.

    Inválido → None (e o caller devolve 400). Vazio = sem filtro (tudo).
    """
    if not periodo:
        return None
    hoje = datetime.utcnow()
    mapa = {
        "7d": timedelta(days=7),
        "30d": timedelta(days=30),
        "90d": timedelta(days=90),
        "6m": timedelta(days=180),
        "12m": timedelta(days=365),
        "15m": timedelta(days=450),
    }
    delta = mapa.get(periodo)
    if delta is None:
        return None
    return hoje - delta


def _aplicar_filtros(q, empresa_id: int, s):
    """Aplica os filtros do painel na query base.

    Devolve ``(q, erro_response)``. ``erro_response`` é tupla (json, status)
    se houve erro de parsing — caller retorna direto.
    """
    ag_id_raw = request.args.get("agrupamento_id")
    if ag_id_raw:
        try:
            ag_id = int(ag_id_raw)
        except ValueError:
            return q, (jsonify({"erro": "agrupamento_id deve ser inteiro"}), 400)
        locais_do_ag = [
            lid
            for (lid,) in s.query(Local.id)
            .filter_by(empresa_id=empresa_id, agrupamento_id=ag_id)
            .all()
        ]
        if locais_do_ag:
            q = q.filter(Verbatim.local_id.in_(locais_do_ag))
        else:
            q = q.filter(Verbatim.id.is_(None))  # zera o resultado

    local_id_raw = request.args.get("local_id")
    if local_id_raw:
        try:
            q = q.filter(Verbatim.local_id == int(local_id_raw))
        except ValueError:
            return q, (jsonify({"erro": "local_id deve ser inteiro"}), 400)

    fonte_id_raw = request.args.get("fonte_id")
    if fonte_id_raw:
        try:
            q = q.filter(Verbatim.fonte_id == int(fonte_id_raw))
        except ValueError:
            return q, (jsonify({"erro": "fonte_id deve ser inteiro"}), 400)

    periodo = request.args.get("periodo")
    if periodo:
        d = _resolver_periodo(periodo)
        if d is None:
            return q, (
                jsonify({"erro": "periodo inválido. Use: 7d, 30d, 90d, 6m, 12m, 15m"}),
                400,
            )
        q = q.filter(Verbatim.data_criacao_original >= d)

    return q, None


def _filtros_efetivos() -> Dict[str, Any]:
    """Retorna dict serializável dos filtros usados (eco para o front)."""
    return {
        k: request.args.get(k)
        for k in ("agrupamento_id", "local_id", "fonte_id", "periodo")
        if request.args.get(k)
    }


# ── Endpoint Nível 1: 4 pilares ────────────────────────────────────────


@cliente_pode_ver_empresa("empresa_id")
def painel_nivel1(empresa_id: int):
    """Totais por pilar (P, D, Pa, A) + métricas consolidadas (Cap. 4)."""
    with db_session() as s:
        q = s.query(
            Verbatim.subpilar,
            Verbatim.tipo,
            func.count(Verbatim.id),
        ).filter(Verbatim.empresa_id == empresa_id)
        q, erro = _aplicar_filtros(q, empresa_id, s)
        if erro is not None:
            return erro
        q = q.group_by(Verbatim.subpilar, Verbatim.tipo)
        rows = q.all()

        # Agrega por pilar e também monta a matriz por subpilar
        # (mesma estrutura do nivel2) para alimentar Índice/Previsibilidade.
        pilares_agg: Dict[str, Dict[str, int]] = {
            p: {"total": 0, "promotor": 0, "conversivel": 0, "detrator": 0, "inativo": 0}
            for p in PILARES_ORDEM
        }
        subpilares_agg: Dict[str, Dict[str, int]] = {
            sp: {"promotor": 0, "conversivel": 0, "detrator": 0, "inativo": 0, "total": 0}
            for sp in SUBPILARES_ORDEM
        }
        outros = {"sem_lastro": 0, "sem_classificacao": 0}
        total_geral = 0

        for subpilar, tipo, qtd in rows:
            total_geral += qtd
            if subpilar in PILAR_DE_SUBPILAR:
                pilar = PILAR_DE_SUBPILAR[subpilar]
                pilares_agg[pilar]["total"] += qtd
                if tipo in pilares_agg[pilar]:
                    pilares_agg[pilar][tipo] += qtd
                subpilares_agg[subpilar]["total"] += qtd
                if tipo in subpilares_agg[subpilar]:
                    subpilares_agg[subpilar][tipo] += qtd
            elif subpilar == "sem_lastro":
                outros["sem_lastro"] += qtd
            else:
                outros["sem_classificacao"] += qtd

        # Constrói matriz com ratios para alimentar as 3 métricas.
        matriz_para_metricas: List[Dict[str, Any]] = []
        for sp in SUBPILARES_ORDEM:
            cell = subpilares_agg[sp]
            ratio = calcular_ratio(cell["promotor"], cell["detrator"])
            matriz_para_metricas.append({**cell, "subpilar": sp, "ratio": ratio})

        # Pilares construídos antes pra passar ao calcular_indice_geral (opção B).
        pilares: List[Dict[str, Any]] = []
        for p in PILARES_ORDEM:
            agg = pilares_agg[p]
            ratio = calcular_ratio(agg["promotor"], agg["detrator"])
            pilares.append(
                {
                    "pilar": p,
                    "nome": NOME_PILAR[p],
                    "total": agg["total"],
                    "promotor": agg["promotor"],
                    "conversivel": agg["conversivel"],
                    "detrator": agg["detrator"],
                    "inativo": agg["inativo"],
                    "ratio": ratio,
                    "faixa": faixa_ratio(ratio),
                }
            )

        # Resolve data_inicio_periodo para reusar em previsibilidade/concentração
        periodo_arg = request.args.get("periodo")
        data_inicio_periodo = _resolver_periodo(periodo_arg) if periodo_arg else None
        filtros_query = {
            "agrupamento_id": request.args.get("agrupamento_id"),
            "local_id": request.args.get("local_id"),
            "fonte_id": request.args.get("fonte_id"),
            "data_inicio_periodo": data_inicio_periodo,
        }

        # Previsibilidade = dispersão pura (lojas + tempo); None quando sem eixo medível.
        previsibilidade = calcular_previsibilidade(empresa_id, s, filtros_query)
        previsib_medida = previsibilidade_medida(empresa_id, s, filtros_query)  # guard T1
        concentracao_pct = calcular_concentracao_detratores(empresa_id, s, filtros_query)
        conc_n_lojas = concentracao_n_lojas(empresa_id, s, filtros_query)  # guard T2
        # Engajamento (CP-E1): 4º indicador — pré-condição operacional (volume/
        # diversidade/consistência) + selo de confiança por volume.
        engaj = engajamento_escopo(empresa_id, s, filtros_query)

        # Texto descritivo do escopo (hotfix UI 2026-05-24).
        from src.models.agrupamento import Agrupamento
        from src.models.empresa import Empresa as _Empresa
        from src.models.fonte import Fonte as _Fonte

        empresa_obj = s.get(_Empresa, empresa_id)
        empresa_nome = empresa_obj.nome if empresa_obj else f"empresa #{empresa_id}"
        ag_nome = None
        if request.args.get("agrupamento_id"):
            try:
                ag = s.get(Agrupamento, int(request.args.get("agrupamento_id")))
                ag_nome = ag.nome if ag else None
            except (ValueError, TypeError):
                pass
        local_nome = None
        if request.args.get("local_id"):
            try:
                loc = s.get(Local, int(request.args.get("local_id")))
                local_nome = loc.nome if loc else None
            except (ValueError, TypeError):
                pass
        fonte_conector = None
        if request.args.get("fonte_id"):
            try:
                fonte = s.get(_Fonte, int(request.args.get("fonte_id")))
                fonte_conector = fonte.conector_tipo if fonte else None
            except (ValueError, TypeError):
                pass

        filtros_descricao = descrever_escopo(
            empresa_nome,
            agrupamento_nome=ag_nome,
            local_nome=local_nome,
            fonte_conector=fonte_conector,
            periodo=periodo_arg,
        )

    # Índice Geral (Manual v8: min(pior_pilar, média) → normalização por partes).
    indice_geral = calcular_indice_geral(matriz_para_metricas, pilares=pilares)
    indice_governado = indice_governado_pelo_pior(matriz_para_metricas, pilares=pilares)

    # Índice PDPA (Manual Cap. 4): a relação em um número + Base (P+D) / Topo (Pa+A).
    pdpa_geral, _ = indice_pdpa(pilares)
    pdpa_base, pdpa_base_vol = indice_pdpa(pilares, codigos={"P", "D"})
    pdpa_topo, pdpa_topo_vol = indice_pdpa(pilares, codigos={"Pa", "A"})

    return jsonify(
        {
            "empresa_id": empresa_id,
            "filtros": _filtros_efetivos(),
            "total_verbatins": total_geral,
            "pilares": pilares,
            "outros": outros,
            # B5 ext. CP-3: métricas consolidadas (Manual Cap. 4)
            "indice_geral": indice_geral,
            "indice_geral_faixa": faixa_indice_geral(indice_geral),
            "indice_geral_governado_pelo_pior": indice_governado,  # nota do card (pior binda)
            # Índice PDPA (manchete): a relação em um número + Base/Topo com volume.
            "indice_pdpa": pdpa_geral,
            "indice_pdpa_base": pdpa_base,
            "indice_pdpa_base_volume": pdpa_base_vol,
            "indice_pdpa_topo": pdpa_topo,
            "indice_pdpa_topo_volume": pdpa_topo_vol,
            "previsibilidade": previsibilidade,
            "previsibilidade_medida": previsib_medida,  # guard T1 (default 70,0 vs medido)
            "concentracao_detratores": concentracao_pct,
            "concentracao_faixa": faixa_concentracao(concentracao_pct),
            "concentracao_n_lojas": conc_n_lojas,  # guard T2 (top-5 trivial c/ poucas lojas)
            # Engajamento (CP-E1): índice 0-100 + componentes + selo de confiança.
            "indice_engajamento": engaj["indice"],
            "engajamento_componentes": engaj["componentes"],
            "engajamento_selo": engaj["selo"],
            "engajamento_selo_emoji": engaj["selo_emoji"],
            "engajamento_volume": engaj["volume"],
            "engajamento_fontes_ativas": engaj["fontes_ativas"],
            "engajamento_fontes_cadastradas": engaj["fontes_cadastradas"],
            # Hotfix UI: texto descritivo do escopo p/ os 3 cards
            "filtros_descricao": filtros_descricao,
        }
    )


# ── Endpoint Nível 2: matriz subpilar × tipo ──────────────────────────


@cliente_pode_ver_empresa("empresa_id")
def painel_nivel2(empresa_id: int):
    """Matriz 12 subpilares × 3 tipos (promotor/conversivel/detrator).

    ``inativo`` aparece como coluna informativa porque ``sem_lastro`` vai
    junto, mas a matriz principal são os 12 subpilares P/D/Pa/A.
    """
    with db_session() as s:
        q = s.query(
            Verbatim.subpilar,
            Verbatim.tipo,
            func.count(Verbatim.id),
        ).filter(Verbatim.empresa_id == empresa_id)
        q, erro = _aplicar_filtros(q, empresa_id, s)
        if erro is not None:
            return erro
        q = q.group_by(Verbatim.subpilar, Verbatim.tipo)
        rows = q.all()

    matriz_agg: Dict[str, Dict[str, int]] = {
        sp: {"promotor": 0, "conversivel": 0, "detrator": 0, "inativo": 0, "total": 0}
        for sp in SUBPILARES_ORDEM
    }
    sem_lastro_agg = {"promotor": 0, "conversivel": 0, "detrator": 0, "inativo": 0, "total": 0}
    sem_classif_agg = {"promotor": 0, "conversivel": 0, "detrator": 0, "inativo": 0, "total": 0}
    total_geral = 0

    for subpilar, tipo, qtd in rows:
        total_geral += qtd
        if subpilar in matriz_agg:
            matriz_agg[subpilar]["total"] += qtd
            if tipo in matriz_agg[subpilar]:
                matriz_agg[subpilar][tipo] += qtd
        elif subpilar == "sem_lastro":
            sem_lastro_agg["total"] += qtd
            if tipo in sem_lastro_agg:
                sem_lastro_agg[tipo] += qtd
        else:
            sem_classif_agg["total"] += qtd
            if tipo in sem_classif_agg:
                sem_classif_agg[tipo] += qtd

    matriz: List[Dict[str, Any]] = []
    for sp in SUBPILARES_ORDEM:
        cell = matriz_agg[sp]
        ratio = calcular_ratio(cell["promotor"], cell["detrator"])
        matriz.append(
            {
                "subpilar": sp,
                "nome": NOME_SUBPILAR[sp],
                "pilar": PILAR_DE_SUBPILAR[sp],
                "promotor": cell["promotor"],
                "conversivel": cell["conversivel"],
                "detrator": cell["detrator"],
                "inativo": cell["inativo"],
                "total": cell["total"],
                "ratio": ratio,
                "faixa": faixa_ratio(ratio),
            }
        )

    return jsonify(
        {
            "empresa_id": empresa_id,
            "filtros": _filtros_efetivos(),
            "total_verbatins": total_geral,
            "matriz": matriz,
            "sem_lastro": sem_lastro_agg,
            "sem_classificacao": sem_classif_agg,
        }
    )


# ── Leitura textual sequencial (Bloco 5 ext. CP-5) ────────────────────


@cliente_pode_ver_empresa("empresa_id")
def painel_leitura(empresa_id: int):
    """Leitura textual sequencial via Sonnet (Manual Cap. 3).

    Chama painel_nivel1 internamente para obter o estado atual, depois
    pede ao Sonnet para interpretar em 2-3 frases. Carregado async no
    UI para não atrasar o painel principal.
    """
    from src.api.painel_leitura import gerar_leitura_sequencial

    resp_n1 = painel_nivel1(empresa_id)
    if isinstance(resp_n1, tuple):
        return resp_n1  # propaga erro (400/403)
    n1 = resp_n1.get_json()
    leitura = gerar_leitura_sequencial(n1 or {})
    return jsonify({"empresa_id": empresa_id, "leitura": leitura})


# ── Exportar XLSX (Bloco 5 CP-3) ──────────────────────────────────────


@cliente_pode_ver_empresa("empresa_id")
def exportar_painel_xlsx(empresa_id: int):
    """Exporta painel (Visão Geral + Detalhamento) em XLSX com 2 sheets."""
    from io import BytesIO

    from flask import send_file
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill

    # Reusa a lógica dos 2 endpoints chamando-os internamente
    resp_n1 = painel_nivel1(empresa_id)
    if isinstance(resp_n1, tuple):
        return resp_n1
    resp_n2 = painel_nivel2(empresa_id)
    if isinstance(resp_n2, tuple):
        return resp_n2
    n1 = resp_n1.get_json()
    n2 = resp_n2.get_json()

    wb = Workbook()
    bold = Font(bold=True)
    header_fill = PatternFill("solid", fgColor="E5E7EB")

    # Sheet 1: Visão Geral
    ws1 = wb.active
    ws1.title = "Visão Geral"
    ws1.append([f"Empresa #{empresa_id} — Painel Executivo (Visão Geral)"])
    ws1["A1"].font = bold
    filtros = n1.get("filtros") or {}
    if filtros:
        ws1.append(["Filtros aplicados:", " | ".join(f"{k}={v}" for k, v in filtros.items())])
    ws1.append([f"Total verbatins: {n1.get('total_verbatins', 0)}"])
    ws1.append([])
    headers1 = [
        "Pilar",
        "Nome",
        "Total",
        "Promotor",
        "Conversível",
        "Detrator",
        "Inativo",
        "Ratio P/D",
        "Faixa",
    ]
    ws1.append(headers1)
    for cell in ws1[ws1.max_row]:
        cell.font = bold
        cell.fill = header_fill
    for p in n1.get("pilares", []):
        ws1.append(
            [
                p["pilar"],
                p["nome"],
                p["total"],
                p["promotor"],
                p["conversivel"],
                p["detrator"],
                p["inativo"],
                p.get("ratio", 0.0),
                p.get("faixa", ""),
            ]
        )
    ws1.append([])
    outros = n1.get("outros") or {}
    if outros:
        ws1.append(["Fora dos 4 pilares:"])
        ws1[ws1.max_row][0].font = bold
        ws1.append(["sem_lastro", outros.get("sem_lastro", 0)])
        ws1.append(["sem_classificação", outros.get("sem_classificacao", 0)])

    # Sheet 2: Detalhamento por Subpilar
    ws2 = wb.create_sheet("Detalhamento por Subpilar")
    ws2.append([f"Empresa #{empresa_id} — Detalhamento por Subpilar"])
    ws2["A1"].font = bold
    if filtros:
        ws2.append(["Filtros aplicados:", " | ".join(f"{k}={v}" for k, v in filtros.items())])
    ws2.append([])
    headers2 = [
        "Pilar",
        "Subpilar",
        "Nome do Subpilar",
        "Promotor",
        "Conversível",
        "Detrator",
        "Inativo",
        "Total",
        "Ratio P/D",
        "Faixa",
    ]
    ws2.append(headers2)
    for cell in ws2[ws2.max_row]:
        cell.font = bold
        cell.fill = header_fill
    for c in n2.get("matriz", []):
        ws2.append(
            [
                c["pilar"],
                c["subpilar"],
                c.get("nome", ""),
                c["promotor"],
                c["conversivel"],
                c["detrator"],
                c["inativo"],
                c["total"],
                c.get("ratio", 0.0),
                c.get("faixa", ""),
            ]
        )
    sl = n2.get("sem_lastro") or {}
    sc = n2.get("sem_classificacao") or {}
    if sl.get("total"):
        ws2.append(
            [
                "—",
                "sem_lastro",
                "(sem ancoragem)",
                "—",
                "—",
                "—",
                sl.get("inativo", 0),
                sl["total"],
                "—",
                "—",
            ]
        )
    if sc.get("total"):
        ws2.append(
            [
                "—",
                "sem classificação",
                "(falha classifier)",
                "—",
                "—",
                "—",
                "—",
                sc["total"],
                "—",
                "—",
            ]
        )

    buf = BytesIO()
    wb.save(buf)
    buf.seek(0)

    fname = f"painel_empresa_{empresa_id}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.xlsx"
    return send_file(
        buf,
        as_attachment=True,
        download_name=fname,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
