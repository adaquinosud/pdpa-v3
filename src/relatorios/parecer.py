"""Parecer Loyall — o entregável comercial de board (PDF na identidade dos slides).

F1: estrutura + narrativa em atos (P1 capa · P2 tese · P3 declara · P4-P6 trai/
encarna · P7 correção · P9 fecho). Ato 4 (remédios + R$) e a síntese executiva
Sonnet ficam pra F2. Tudo aqui é LEITURA de dado persistido + reuso das funções
do Explorar — ZERO LLM.

``montar_dados`` alimenta a forma editorial aprovada. Campos com dado vivo
(tese, funil, corrente ORIGEM, defasagem, quadro) vêm das funções; campos
editoriais (os pilares que a IA não menciona, citações curadas, leituras dos
atos) são melhor-esforço da base viva e ganham curadoria/Sonnet na F2.
"""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from src.utils.mascarar_pii import mascarar_identificadores
from src.utils.fuso import para_brasilia

# Fontes bundladas (Gelasio — clone métrico de Georgia, Apache) p/ o @font-face:
# base_url passado ao WeasyPrint resolve url('Gelasio.ttf').
FONTS_BASE_URL = (Path(__file__).parent / "fonts").as_uri() + "/"
PROMPT_SINTESE = Path(__file__).parent / "prompts" / "parecer_sintese_v1.md"
# Versão da síntese: entra no dados_hash → mexer no prompt invalida o cache
# (senão o parecer regenerado devolve a prosa velha). Bump ao editar o prompt.
# ⚠️ SEM EXCEÇÃO POR CUSTO. Ao remover a saída `essencia` do prompt eu argumentei
# para não bumpar: o campo não era lido por ninguém, e o bump custaria R$ 0,45 sem
# mudar o produto. O argumento de custo estava certo e a conclusão errada — uma
# versão cobrindo DOIS textos de prompt é a divergência silenciosa desta casa
# inteira (a mesma família do `dados_hash` que não distingue medido-zero de
# não-medido, e das duas camadas formatando o mesmo decimal). Registrar a ressalva
# no Contexto-Mestre não substitui: o doc serve a quem lê o doc, a versão serve a
# quem lê o código. Prompt mudou → bump, e o custo entra na mesa (§13), não no
# lugar da regra.
# v2.4 (25/11): bloco SEM FERIDA (o dano espalhado) e a ferida "chega eleita". Toda síntese
# guardada fica velha; regenera quando alguém abre o Parecer (sob demanda, não na noturna).
PROMPT_SINTESE_VER = "v2.4-sem-ferida"

# Pilar PDPA → prática do Caminho (premissa; o Manual é a fonte canônica):
# P Precisão→Integridade · D Disponibilidade→Presença · Pa Parceria→Conexão ·
# A Aconselhamento→Contribuição.
_PRATICA = {"P": "Integridade", "D": "Presença", "Pa": "Conexão", "A": "Contribuição"}
_PRATICA_ORDEM = ["P", "D", "Pa", "A"]
_PRIO_ORDEM = {"alto": 0, "medio": 1, "baixo": 2}
# Rótulo de valência p/ exibição (o valor de enum 'conversivel' não tem acento):
_VAL_LABEL = {"promotor": "promotor", "conversivel": "conversível", "detrator": "detrator"}
# ── Config do gate de maturidade da conduta (calibrável pós-Localiza) ─────────
# resolve/causa só são JULGADAS com lastro temporal — caso recente 'não resolvido'
# é andamento, não falha. Maduro = reclamação criada há > `dias`; base madura =
# >= `pct_min`% dos casos maduros. Nomeado (não literal) p/ ajuste fácil.
MATURIDADE_CONFIG = {"dias": 30, "pct_min": 50}

_MESES = [
    "",
    "janeiro",
    "fevereiro",
    "março",
    "abril",
    "maio",
    "junho",
    "julho",
    "agosto",
    "setembro",
    "outubro",
    "novembro",
    "dezembro",
]
_NIVEIS = ["essencia", "significado", "direcao", "caminho", "resultado"]
_NIVEL_PT = {
    "essencia": "Essência",
    "significado": "Significado",
    "direcao": "Direção",
    "caminho": "Caminho",
    "resultado": "Resultado",
}
_DESFECHO_LABEL = {
    "nao_respondida": "não respondida",
    "respondida_sem_avaliacao": "sem avaliação",
    "respondida_em_disputa": "em disputa",
    "resolvido": "resolvidos",
    "nao_resolvido": "não resolvidos",
    "abandonado": "abandonados",
    "nao_rastreado": "fora de rastreio",
}


def _conc_ra(s, empresa_id: int) -> Dict[str, Any]:
    """Concentração das reclamações RA por subpilar (verbatins de fonte RA)."""
    from sqlalchemy import func

    from src.models.fonte import Fonte
    from src.models.verbatim import Verbatim

    rows = (
        s.query(Verbatim.subpilar, func.count(Verbatim.id))
        .join(Fonte, Fonte.id == Verbatim.fonte_id)
        .filter(
            Verbatim.empresa_id == empresa_id,
            Verbatim.subpilar.isnot(None),
            Fonte.conector_tipo == "reclame_aqui",
        )
        .group_by(Verbatim.subpilar)
        .all()
    )
    por_sub = {sub: int(n) for sub, n in rows}
    return {"por_sub": por_sub, "total": sum(por_sub.values())}


def _ferida_por_fonte(s, empresa_id: int, subpilar: Optional[str]) -> Optional[Dict[str, Any]]:
    """Decompõe os detratores/promotores do subpilar-FERIDA por conector de fonte.

    ⚠️ Existe porque a tese apresentava o ReclameAqui e "todas as fontes" como duas
    leituras que se confirmam — e na BEXP a segunda é 74% a primeira (26 dos 35
    detratores de Mutualidade são RA, e o RA é 56 de 1.006 verbatins da empresa).
    Sem esta quebra o LLM não tem como saber que está contando a mesma fonte duas
    vezes.

    Devolve ``{det, prom, dominante, dominante_det, dominante_pct, det_sem_dominante,
    prom_sem_dominante, por_fonte}`` — ou ``None`` sem subpilar/base. O ratio de cada
    recorte NÃO é calculado aqui: quem lê aplica ``calcular_ratio`` (régua única)."""
    from sqlalchemy import func

    from src.models.fonte import Fonte
    from src.models.verbatim import Verbatim

    if not subpilar:
        return None
    rows = (
        s.query(Fonte.conector_tipo, Verbatim.tipo, func.count(Verbatim.id))
        .join(Verbatim, Verbatim.fonte_id == Fonte.id)
        .filter(Verbatim.empresa_id == empresa_id, Verbatim.subpilar == subpilar)
        .group_by(Fonte.conector_tipo, Verbatim.tipo)
        .all()
    )
    if not rows:
        return None
    por_fonte: Dict[str, Dict[str, int]] = {}
    for conector, tipo, n in rows:
        d = por_fonte.setdefault(conector, {"det": 0, "prom": 0})
        if tipo == "detrator":
            d["det"] += n
        elif tipo == "promotor":
            d["prom"] += n
    det = sum(v["det"] for v in por_fonte.values())
    prom = sum(v["prom"] for v in por_fonte.values())
    if not det:
        return None
    dominante = max(por_fonte, key=lambda k: por_fonte[k]["det"])
    dd = por_fonte[dominante]
    return {
        "det": det,
        "prom": prom,
        "dominante": dominante,
        "dominante_det": dd["det"],
        "dominante_prom": dd["prom"],
        "dominante_pct": round(100 * dd["det"] / det),
        "det_sem_dominante": det - dd["det"],
        "prom_sem_dominante": prom - dd["prom"],
        "por_fonte": por_fonte,
    }


def _janela_ra(s, empresa_id: int):
    """Janela (min, max) de ``Caso.criado_em_origem`` dos casos de fonte RA — declara
    o PERÍODO da coleta ao lado do total. Derivada do DADO (nunca hardcoded); vale p/
    qualquer empresa. (None, None) se não houver caso RA com data."""
    from sqlalchemy import func

    from src.models.caso import Caso
    from src.models.fonte import Fonte

    mn, mx = (
        s.query(func.min(Caso.criado_em_origem), func.max(Caso.criado_em_origem))
        .join(Fonte, Fonte.id == Caso.fonte_id)
        .filter(Caso.empresa_id == empresa_id, Fonte.conector_tipo == "reclame_aqui")
        .one()
    )
    return mn, mx


def _citacoes(s, empresa_id: int, k: int = 2) -> List[Dict[str, Any]]:
    """Citações reais curadas: detratores RA de casos com a CAUSA NÃO RESOLVIDA,
    texto ESPESSO (>200 chars — carrega fato concreto). Ordena do mais espesso
    (mais substância) e pega ``k``. Trunca só na exibição (≤280, corte em palavra)."""
    from src.models.caso import Caso
    from src.models.fonte import Fonte
    from src.models.verbatim import Verbatim

    rows = (
        s.query(Verbatim.texto, Caso.criado_em_origem)
        .join(Fonte, Fonte.id == Verbatim.fonte_id)
        .join(Caso, Caso.id == Verbatim.caso_id)  # inner: precisa do caso p/ causa
        .filter(
            Verbatim.empresa_id == empresa_id,
            Fonte.conector_tipo == "reclame_aqui",
            Verbatim.tipo == "detrator",
            Verbatim.tem_texto.is_(True),
            Verbatim.texto.isnot(None),
            Caso.causa_resolvida.isnot(True),  # causa NÃO resolvida (false ou pendente)
        )
        .all()
    )
    grossos = []
    for texto, dt in rows:
        t = " ".join((texto or "").split())
        if len(t) > 200:  # espesso: tem fato concreto, não desabafo genérico
            grossos.append((len(t), t, dt))
    grossos.sort(key=lambda x: -x[0])
    out = []
    for _n, t, dt in grossos[:k]:
        disp = t if len(t) <= 280 else t[:279].rsplit(" ", 1)[0] + "…"
        # LGPD: o PDF circula como anexo — remove identificador de terceiro do corpo
        # (o RA só mascara o username; placa/protocolo/CPF no texto vinham crus).
        disp = mascarar_identificadores(disp)
        fonte = f"caso {_MESES[dt.month][:3]}/{dt.year}" if dt else "ReclameAqui"
        out.append({"texto": disp, "fonte": fonte})
    return out


# ── Preferência de citação: on-label + português (retoque 1) ──
# Ordena a ESCOLHA da citação (não muda dado/volume): prefere o exemplo que (a) não
# é espanhol e (b) compartilha raiz de palavra com o tema_label. Fallback = 1º com
# texto (o mais central). Resolve os 2 outliers: citação em espanhol e elogio num
# tema detrator.
_STOPWORDS_LABEL = {
    "de",
    "da",
    "do",
    "das",
    "dos",
    "e",
    "ou",
    "a",
    "o",
    "as",
    "os",
    "no",
    "na",
    "nos",
    "nas",
    "em",
    "um",
    "uma",
    "com",
    "sem",
    "por",
    "para",
    "pra",
    "que",
    "se",
    "ao",
    "mais",
    "muito",
    "nao",
    "não",
    "ja",
    "já",
}
# Marcadores ES-only de alto sinal (não ocorrem em PT) — heurística leve.
_MARCADORES_ES = {
    "quiero",
    "cuando",
    "entiendo",
    "señor",
    "señora",
    "usted",
    "ustedes",
    "también",
    "hicieron",
    "tengo",
    "hacer",
    "hacen",
    "aplicación",
    "además",
    "muy",
    "pero",
    "gracias",
    "cuenta",
    "hola",
    "través",
    "aquí",
}


def _tokens_label(label: str) -> List[str]:
    """Palavras-chave do label (sem stopword, len>=4) p/ casar raiz na citação."""
    return [
        w
        for w in re.findall(r"[0-9a-zà-ÿ]+", (label or "").lower())
        if len(w) >= 4 and w not in _STOPWORDS_LABEL
    ]


def _casa_label(texto: str, tokens: List[str]) -> bool:
    """True se a citação contém a RAIZ (prefixo 5) de alguma palavra-chave do label
    — 'cobrança' (raiz 'cobra') casa 'cobrado/cobraram'."""
    low = texto.lower()
    return any(tok[:5] in low for tok in tokens)


def _parece_espanhol(texto: str) -> bool:
    """Heurística leve: presença de marcador ES-only como palavra inteira."""
    return bool(set(re.findall(r"[a-zà-ÿ]+", texto.lower())) & _MARCADORES_ES)


def _temas_voz(s, empresa_id: int, k: int = 5) -> Dict[str, List[Dict[str, Any]]]:
    """Top-``k`` temas por valência (empresa-wide), com citação representativa
    mascarada. Base = temas nas manifestações públicas COM TEXTO, todas as fontes
    (o pipeline não filtra fonte; rating-only não temiza — sem texto, sem cluster).

    Agrega ``TemaCache`` por ``tema_label`` somando ``volume`` cross-GRÃO e
    cross-subpilar. Os grãos do cache são DISJUNTOS (paralelos, não rollup): cada
    verbatim cai em UM bucket ``agrupamento_id:subpilar:tipo`` pelo seu próprio
    agrupamento (via local); o grão ``agrupamento_id IS NULL`` é o dos verbatins
    SEM agrupamento (ex.: RA, nível-empresa), não um rollup dos agrupamentos. Logo
    somar todos os grãos conta cada verbatim uma vez — sem dupla contagem. NÃO
    filtrar por ``agrupamento_id`` era o bug: promotores viviam só em grãos de loja
    e a coluna "onde já encanta" saía vazia.

    A citação vem do ``exemplos_verbatim_ids`` do maior contribuinte do label,
    ≤15 palavras, preferindo o exemplo em PORTUGUÊS que CASA o label (retoque 1);
    fallback = o 1º com texto (centroid-first → o mais central). Só o mascarador de
    IDENTIFICADOR estruturado roda (placa/CPF/protocolo… = dado sensível de quem
    reclama). NOME de pessoa NÃO é mascarado nem pulado: é funcionário elogiado pelo
    cliente — sinal positivo, não vazamento de terceiro."""
    import json as _json

    from src.models.temas import TemaCache
    from src.models.verbatim import Verbatim
    from src.temas.rotulador import tema_elegivel

    rows = (
        s.query(
            TemaCache.tipo,
            TemaCache.tema_label,
            TemaCache.volume,
            TemaCache.exemplos_verbatim_ids,
        )
        # "sem detalhe" conta, nunca é tema da voz (não é onde dói nem onde encanta)
        .filter(TemaCache.empresa_id == empresa_id, tema_elegivel(TemaCache.tema_label)).all()
    )
    # (tipo, label) → volume somado + exemplos do maior contribuinte
    agg: Dict[tuple, Dict[str, Any]] = {}
    for tipo, label, vol, exemplos in rows:
        cur = agg.get((tipo, label))
        if cur is None:
            agg[(tipo, label)] = {"volume": vol, "exemplos": exemplos, "_top": vol}
        else:
            cur["volume"] += vol
            if vol > cur["_top"]:
                cur["exemplos"], cur["_top"] = exemplos, vol

    def _citacao(exemplos_json, label, tipo) -> Optional[str]:
        """Escolhe a citação. VALÊNCIA é REQUISITO (item 4): só verbatim do mesmo ``tipo`` do
        tema ilustra — nunca o oposto (elogio jamais ilustra tema detrator). Idioma é
        PREFERÊNCIA (PT ∧ on-label > PT > 1º da valência). Sem candidato da valência certa →
        None: o tema aparece SEM citação. Ausência é honesta; citação errada destrói a peça."""
        try:
            ids = _json.loads(exemplos_json) if exemplos_json else []
        except (ValueError, TypeError):
            ids = []
        cands = []  # SÓ verbatins da valência do tema, em ordem centroid-first
        for vid in ids:
            v = s.get(Verbatim, vid)
            if v and v.texto and v.tem_texto is not False and v.tipo == tipo:  # TRAVA de valência
                palavras = " ".join(v.texto.split()).split()
                cands.append(" ".join(palavras[:15]) + ("…" if len(palavras) > 15 else ""))
        if not cands:
            return None  # sem candidato da valência certa → tema sem citação
        alvo = _tokens_label(label)
        for t in cands:  # preferência 1: português E casa o label
            if not _parece_espanhol(t) and _casa_label(t, alvo):
                return mascarar_identificadores(t)
        for t in cands:  # preferência 2: português (valência já garantida)
            if not _parece_espanhol(t):
                return mascarar_identificadores(t)
        return mascarar_identificadores(cands[0])  # valência certa; idioma é só preferência

    out: Dict[str, List[Dict[str, Any]]] = {"detrator": [], "promotor": []}
    for tipo in ("detrator", "promotor"):
        itens = sorted(
            ((label, dd) for (tp, label), dd in agg.items() if tp == tipo),
            key=lambda x: -x[1]["volume"],
        )[:k]
        out[tipo] = [
            {
                "nome": label,
                "volume": dd["volume"],
                "citacao": _citacao(dd["exemplos"], label, tipo),
            }
            for label, dd in itens
        ]
    return out


def _corrente(analises, nome_map) -> Dict[str, Any]:
    """Monta a cadeia ORIGEM (5 níveis) a partir das ``OrigemAnalise``. A ruptura
    é o nível de gravidade mais a montante; abaixo dela os elos HERDAM."""
    if not analises:
        return {"elos": [], "ruptura_frase": None}
    from src.pesquisa.origem import forma_degradada  # tabela de formas degradadas

    por_nivel: Dict[str, list] = {}
    for a in analises:
        por_nivel.setdefault(a.nivel, []).append(a)
    grav = [n for n in _NIVEIS if any(x.lado == "gravidade" for x in por_nivel.get(n, []))]
    ruptura_nivel = grav[0] if grav else None
    ruptura_frase = None
    elos, passou = [], False
    for n in _NIVEIS:
        grp = por_nivel.get(n, [])
        cel = None  # célula da forma degradada (só p/ elos ABAIXO da ruptura)
        if n == ruptura_nivel:
            estado, tag, passou = "ruptura", "ruptura", True
            ruptura_frase = next((x.justificativa for x in grp if x.justificativa), None)
        elif passou:
            # 6a: abaixo da ruptura, o rótulo deixa de ser "HERDA" genérico e vira a
            # forma nomeada da célula (rompido→afetado); fallback "herda" se faltar.
            estado = "herda"
            cel = forma_degradada(ruptura_nivel, n)
            tag = cel["curto"] if cel else "herda"
        elif grp and all(x.lado == "solidez" for x in grp):
            estado, tag = "forca", "força"
        elif grp:
            estado, tag = "herda", "herda"
        else:
            continue  # nível sem análise e antes da ruptura → não inventa elo
        if grp:
            subs = " · ".join(nome_map.get(x.subpilar, x.subpilar) for x in grp)
            texto = next((x.justificativa for x in grp if x.justificativa), None) or subs
        elif cel and cel.get("frase"):
            texto = cel["frase"]  # sem gap próprio → a frase da degradação preenche
        else:  # sem gap e sem frase → "—" (item 3)
            texto = None
        elos.append(
            {
                "nivel": _NIVEL_PT[n],
                "estado": estado,
                "tag": tag,
                "texto": texto,
                "degradada": cel is not None,  # 6b: elo degradado → ancoragem (não compressão)
                "cel": cel,  # {curto, frase, nucleo_kw} p/ o guard; None se não degradada
            }
        )
    return {"elos": elos, "ruptura_frase": ruptura_frase}


def _rung(faixa, gargalo_cod=None) -> Dict[str, Any]:
    """Faixa topo/base do quadro → só subpilares com sinal relevante (corta neutros),
    carregando valência + faixa (o P7 mostra a cor, não só o nome). ``gargalo_cod`` (pilar):
    marca "elo travado" nos subpilares do pilar-gargalo em CRÍTICO ou FRACO (ratio<1,0) — os
    elos realmente quebrados —, por FAIXA e não por posição (NÃO "o menor ratio do pilar", que
    marcaria alguém até num pilar saudável). Se NENHUM subpilar do pilar-gargalo está <1,0, nada
    é marcado e o pilar trava pelo agregado: ``eixos_leitura`` ainda nomeia o pilar (estado
    explícito §7). >1 abaixo de 1,0 → marca todos. Opção ANOTAR — não reordena topo/base."""
    from src.api.painel import eh_elo_travado

    subs = []
    tem_gargalo = False
    for p in faixa.pilares:
        for c in p.subpilares:
            if c.total and (c.faixa in ("critico", "atencao") or c.valencia == "detrator"):
                eh_g = eh_elo_travado(c.subpilar, gargalo_cod, c.ratio)  # régua canônica (nº)
                tem_gargalo = tem_gargalo or eh_g
                subs.append(
                    {
                        "nome": c.nome,
                        "critico": c.faixa == "critico",
                        "valencia": c.valencia,
                        "faixa": c.faixa,
                        "gargalo": eh_g,  # este subpilar é do pilar que trava a sequência
                    }
                )
    return {"frase": faixa.frase, "subpilares": subs, "leitura": None, "tem_gargalo": tem_gargalo}


def _eixos_leitura(fer_sub, fer_nome, gargalo_cod, gargalo_nome) -> Optional[str]:
    """Leitura ASSEMBLATIVA ($0, sem LLM) dos dois eixos: onde DÓI (ferida-RA) × o que
    TRAVA primeiro na sequência (gargalo). Coincidem → diz isso; divergem → a divergência é a
    leitura. None → sem gargalo (nada travado) ou sem ferida (nada abaixo do empate com base).

    A divergência depende de ONDE cada um está na ordem do Lastro: o gargalo antes da ferida
    é causa a montante ("calibrar evita que cheguem assim"); a ferida antes do gargalo NÃO é
    consequência dele, e a frase não pode dizer que é. Topo = Pa/A, base = P/D."""
    from src.api.painel import PILAR_DE_SUBPILAR, PILARES_ORDEM

    if not gargalo_cod or not fer_sub:
        return None
    fer_pilar = PILAR_DE_SUBPILAR.get(fer_sub)
    if fer_pilar == gargalo_cod:
        return (
            f"A ferida ({fer_nome}) e o elo que trava a sequência são o mesmo pilar "
            f"({gargalo_nome}) — atacar aqui sustenta o resto."
        )
    base = ("P", "D")
    if gargalo_cod in base and fer_pilar not in base:
        return (
            f"A ferida está no topo ({fer_nome}); o elo que trava a sequência vem da base "
            f"({gargalo_nome}). Consertar a ferida atende quem já chegou irritado; calibrar o elo "
            f"travado evita que cheguem assim."
        )
    if PILARES_ORDEM.index(gargalo_cod) < PILARES_ORDEM.index(fer_pilar):
        return (
            f"A ferida está em {fer_nome}; o elo que trava a sequência vem antes dela "
            f"({gargalo_nome}). Consertar a ferida atende quem já chegou irritado; calibrar o elo "
            f"travado evita que cheguem assim."
        )
    return (
        f"A ferida ({fer_nome}) vem antes do elo que trava a sequência ({gargalo_nome}): não é "
        f"consequência dele. São duas frentes — a ferida concentra as críticas, o elo travado é "
        f"onde a sequência quebra."
    )


def _ato4(s, empresa_id: int, empresa_nome: str) -> Dict[str, Any]:
    """Ato 4: remédios (``consolidar_acoes``) organizados pelas 4 práticas do
    Caminho + R$ recuperável (estoque). Omite o R$ se não houver LTV de loja."""
    from src.governanca.impacto_rs import rs_estoque
    from src.planos.consolidar import consolidar_acoes
    from src.relatorios.gates import bloquear_se_acao_stale

    itens = consolidar_acoes(empresa_id)
    # GATE (prioridade 1): o Parecer não imprime remédio de leitura stale — bloqueia. O
    # bloqueio é ANTES da síntese Sonnet (montar_dados propaga → route devolve 409).
    bloquear_se_acao_stale(itens, empresa_id, empresa_nome)
    itens = sorted(itens, key=lambda x: _PRIO_ORDEM.get(x.prioridade, 1))
    por_prat: Dict[str, list] = {}
    for it in itens:
        if it.pilar in _PRATICA:
            por_prat.setdefault(it.pilar, []).append(
                {"texto": it.texto, "subpilar_nome": it.subpilar_nome, "prioridade": it.prioridade}
            )
    praticas = [
        {"nome": _PRATICA[p], "pilar": p, "acoes": por_prat[p][:3]}
        for p in _PRATICA_ORDEM
        if p in por_prat
    ]

    est = rs_estoque(s, empresa_id)
    total = sum(v.get("valor") or 0 for v in est.values())
    rs = {"estoque": round(total)} if total else None  # sem LTV → None (omite a seção)
    return {"praticas": praticas, "rs": rs}


def leituras_independentes(d: Dict[str, Any]) -> List[str]:
    """Instrumentos DISTINTOS que sustentam a tese — não linhas da tabela.

    ⚠️ A dek dizia "quatro leituras independentes" como literal fixo, e na BEXP são
    três linhas — das quais DUAS (voz pública e conduta) saem do MESMO instrumento,
    o ReclameAqui. Contar linhas infla; o que importa é de quantos instrumentos
    diferentes o sinal vem. Derivado do dado, nunca escrito à mão."""
    fontes = []
    if (d.get("tese", {}).get("voz", {}) or {}).get("total"):
        fontes.append("ReclameAqui")  # voz pública E conduta saem daqui — conta UMA vez
    elif d.get("ato2a", {}).get("maturidade", {}).get("n_casos"):
        fontes.append("ReclameAqui")
    if (d.get("tese", {}).get("profundidade", {}) or {}).get("nivel"):
        fontes.append("análise ORIGEM")
    if d.get("tem_sonda"):
        fontes.append("sondagem de IA")
    _ff = (d.get("tese", {}) or {}).get("ferida_fontes") or {}
    outras = [f for f in (_ff.get("por_fonte") or {}) if f != "reclame_aqui"]
    if outras and "demais fontes públicas" not in fontes:
        fontes.append("demais fontes públicas")
    return fontes


def _facts_sintese(d: Dict[str, Any]) -> Dict[str, Any]:
    """Fatos crus (sem prosa) que alimentam a síntese Sonnet + o hash do cache.
    Chaves AUTO-DESCRITIVAS: a concentração RA e o diagnóstico do subpilar são
    métricas DISTINTAS (o prompt exige separá-las — nada de '62% são detratores')."""
    t, v = d["tese"], d["tese"]["voz"]
    _ato3 = d.get("ato3", {})
    facts = {
        "empresa": d["empresa_nome"],
        # EIXO 1 — ONDE DÓI: a ferida (subpilar de mais detratores no agregado).
        "ferida": t["subpilar_nome"],
        # ⚠️ A ferida DECOMPOSTA POR FONTE. Sem isto o LLM apresentava o ReclameAqui e
        # "todas as fontes" como duas leituras que se confirmam — e na BEXP a segunda é
        # 74% a primeira (26 dos 35 detratores). O agregado NÃO é leitura independente
        # quando uma fonte domina; ele CONTÉM a primeira.
        "ferida_por_fonte": t.get("ferida_fontes"),
        # EIXO 2 — O QUE TRAVA PRIMEIRO: o elo travado (pilar do gargalo sequencial +
        # subpilar(es) crítico/fraco dele). DISTINTO da ferida — o prompt exige separá-los.
        # pilar None → nada trava antes da ferida (aí, e só aí, vale "caso a caso").
        "elo_travado": {
            "pilar": _ato3.get("gargalo_nome"),
            "subpilares": [
                sp["nome"]
                for fx in ("topo", "base")
                for sp in (_ato3.get(fx, {}) or {}).get("subpilares", [])
                if sp.get("gargalo")
            ],
            "coincide_com_ferida": bool(_ato3.get("ferida_no_gargalo")),
        },
        # DOIS universos DISTINTOS, cada um com sua ``base`` explícita (como o
        # ``conduta`` faz com ``*_base``). Antes vinham juntos sob ``voz_publica``
        # sem rótulo → o Sonnet colava ("aprofunda") e produzia número impossível
        # (intensidade > concentração é normal: universo mais amplo). Separados +
        # rotulados, o prompt consegue exigir a base de cada um na prosa.
        # Sem reclamação RA coletada → SEM números: o 0 viraria '0% das reclamações'.
        "concentracao_ra": (
            {
                "pct": v["pct"],  # % das reclamações RA que caem no subpilar-ferida
                "n_no_subpilar": v["n"],
                "total": v["total"],
                "base": "reclamações no ReclameAqui",  # SÓ RA
            }
            if v["total"]
            else {"sem_base": True, "base": "reclamações no ReclameAqui — nenhuma coletada"}
        ),
        "intensidade_voz_total": {
            "detratores": v["detratores"],  # contagem all-time do subpilar
            "promotores": v["promotores"],
            "ratio": v["ratio"],
            # ⚠️ ESCOPO = o subpilar-ferida, NÃO a empresa. Sem esta chave o Sonnet
            # escreveu "ratio agregado de 0,11" na 29 (28/10/2026), lido como o número
            # da empresa — cuja razão na base inteira era 8,6.
            "subpilar": t["subpilar_nome"],
            # base = todas as fontes (RA + demais canais + nota-sem-texto), só do subpilar
            "base": "manifestações públicas de todas as fontes, só deste subpilar",
        },
        # maturidade da base: se imatura, a conduta NÃO deve ser acusada (bug 4):
        "base_madura": d["ato2a"]["maturidade"]["madura"],
        "maduros_pct": d["ato2a"]["maturidade"]["maduros_pct"],
        # Conduta: responde é imediato (sempre). resolve/causa SÓ entram quando a
        # base é madura — imatura NÃO recebe os números (Sonnet não tem o que citar).
        # Sem caso RA → a conduta NÃO é medida: sem números (o 0 viraria 'responde 0%').
        "conduta": (
            {
                "sem_base": True,
                "motivo": "nenhuma reclamação do ReclameAqui coletada; conduta não medida",
            }
            if d["ato2a"].get("sem_base")
            else {
                # CADA taxa tem base PRÓPRIA (item 5 — não misturar denominadores):
                "responde_pct": t["conduta"]["responde"],
                "responde_base": (
                    "da base madura (queixas antigas o bastante para já terem sido "
                    "respondidas), NÃO o total"
                ),
                **(
                    {
                        "resolve_pct": t["conduta"]["resolve"],
                        "resolve_base": "dos casos avaliados",
                        # % em que a EMPRESA atacou a causa-raiz (consertou, não só
                        # compensou). NÃO é '% em que a empresa é a causa' — não inverter.
                        # Base = casos com desfecho classificado (NÃO 'ocorrências'/'resolvidos').
                        "enfrenta_a_causa_pct": t["conduta"]["causa"],
                        "enfrenta_a_causa_base": "dos casos com desfecho classificado",
                    }
                    if d["ato2a"]["maturidade"]["madura"]
                    else {}
                ),
            }
        ),
        "ruptura_nivel": t["profundidade"]["nivel"],
        "ruptura_frase": t["profundidade"]["frase"],
        "consultam_ia_pct": d["ato2c"]["stat"]["pct"],
        "consultam_ia_populacao": d["ato2c"]["stat"]["populacao"],
        "ias": ["ChatGPT", "Gemini", "Claude"],
        # ⚠️ A5 — o COLAPSO FALSY na terceira superfície (§6.21.0). `encaminhamentos`
        # chegava como [] tanto para "não sondado" quanto para "sondado e ninguém
        # citado", e o LLM não tinha como distinguir — escrevia a leitura conservadora
        # por sorte da instrução, não por saber o estado. Agora o ESTADO vai junto.
        "sonda_estado": (
            "nao_sondado"
            if not d.get("tem_sonda")
            else ("sem_encaminhamento" if not d["ato2c"]["encaminhamentos"] else "com_dado")
        ),
        "encaminhamentos": d["ato2c"]["encaminhamentos"],
        # Só os CONCORRENTES de fato (o resto é canal de reclamação / SAC do
        # fabricante). None = leitura anterior à categorização.
        "concorrentes_n": d["tese"]["vitrine"]["n_concorrentes"],
        "topo": [
            {"nome": sp["nome"], "valencia": sp.get("valencia"), "critico": sp.get("critico")}
            for sp in d["ato3"]["topo"]["subpilares"]
        ],
        "base": [
            {"nome": sp["nome"], "valencia": sp.get("valencia"), "critico": sp.get("critico")}
            for sp in d["ato3"]["base"]["subpilares"]
        ],
        # p/ comprimir (essencia) e extrair os 3 pilares que a IA não menciona:
        "essencia_declarada": d["ato1"]["essencia"],
        "identidade_ia_vs_essencia": d["ato1"].get("identidade_vs_essencia"),
        # elos com justificativa PRÓPRIA (não degradados) → compressão (corrente_nucleo):
        "corrente_elos": [
            {"nivel": el["nivel"], "texto": el["texto"]}
            for el in d["ato2b"]["corrente"]
            if el.get("texto") and not el.get("degradada")
        ],
        # elos DEGRADADOS (6b) → ancoragem na ferida, mantendo o núcleo da célula.
        # Núcleo = curto/frase canônica; a âncora é a `ferida` (subpilar) já nos fatos.
        "corrente_degradada": [
            {
                "nivel": el["nivel"],
                "nucleo": (el["cel"] or {}).get("curto"),
                "nucleo_kw": (el["cel"] or {}).get("nucleo_kw"),  # guard (a)
                "frase_canonica": (el["cel"] or {}).get("frase"),
            }
            for el in d["ato2b"]["corrente"]
            if el.get("degradada") and el.get("cel")
        ],
    }
    if d.get("ferida_estado") == "sem_ferida":
        # Sem ferida, o modelo NÃO recebe eixo de ferida (nem a voz/intensidade dela, que
        # sairiam do fallback "Relação"): recebe a DISPERSÃO. As outras empresas não passam
        # por aqui, então os fatos delas — e o hash da síntese — não mudam.
        for k in ("ferida", "ferida_por_fonte", "concentracao_ra", "intensidade_voz_total"):
            facts.pop(k, None)
        facts["elo_travado"].pop("coincide_com_ferida", None)
        disp = d["dispersao"]
        facts["sem_ferida"] = True
        facts["dispersao"] = {
            "posicoes_no_negativo": disp["n"],
            "manifestacoes_nelas": disp["manifestacoes"],
            "total_da_base": disp["total"],
            "posicoes": [{"nome": p["nome"], "ratio": p["ratio"]} for p in disp["posicoes"]],
        }
    return facts


def sintetizar_parecer(
    empresa_id: int, d: Dict[str, Any], *, gerar_fn: Optional[Callable] = None
) -> Dict[str, Any]:
    """Síntese executiva (abertura + fecho) via Sonnet, SOB DEMANDA e CACHEADA por
    ``dados_hash`` em ``relatorio_cache`` (secao='parecer_sintese'). Só chama o LLM
    quando os fatos mudam. ``gerar_fn`` injetável (testes/preview)."""
    from src.models.relatorio_cache import RelatorioCache
    from src.utils.db import db_session

    facts = _facts_sintese(d)
    fhash = hashlib.sha256(
        (PROMPT_SINTESE_VER + json.dumps(facts, sort_keys=True, ensure_ascii=False)).encode()
    ).hexdigest()[:32]

    with db_session() as s:
        row = (
            s.query(RelatorioCache)
            .filter_by(empresa_id=empresa_id, escopo_hash="empresa", secao="parecer_sintese")
            .first()
        )
        if row is not None and row.dados_hash == fhash and row.conteudo_json:
            return json.loads(row.conteudo_json)

    if gerar_fn is None:
        from src.anomalias.editorial import _chamar_sonnet
        from src.sonda_ia.classificador import _extrair_json_aninhado

        def gerar_fn(payload):  # noqa: E731
            # parecer_sintese_v1.md (≥1024 tok) → prompt caching (texto do system idêntico).
            from src.api.painel import regra_metrica_para_prompt

            return _chamar_sonnet(
                payload,
                PROMPT_SINTESE,
                parse_fn=_extrair_json_aninhado,
                cachear=True,
                regra_extra=regra_metrica_para_prompt(),
            )

    data = gerar_fn(facts)
    from src.custos.odometro import registrar

    registrar(
        empresa_id, "parecer_sintese", [("parecer_sintese", data.get("_in"), data.get("_out"))]
    )
    # 6b: guard das frases ANCORADAS — (a) núcleo (nucleo_kw) + (b) âncora (ferida).
    # Falha em qualquer → dropa o nível (template cai na canônica 6a); loga o motivo.
    import logging

    from src.pesquisa.origem import validar_ancora

    _deg = {c["nivel"]: c for c in facts.get("corrente_degradada", [])}
    _ferida = facts.get("ferida")
    corrente_ancorado = {}
    for nivel, frase in (data.get("corrente_ancorado") or {}).items():
        cel = _deg.get(nivel)
        if not cel:
            continue
        ok, motivo = validar_ancora(frase, cel, _ferida)
        if ok:
            corrente_ancorado[nivel] = frase
        else:
            logging.getLogger(__name__).warning(
                "parecer 6b: âncora descartada → fallback canônico "
                "(empresa=%s, nivel=%s, motivo=%s)",
                empresa_id,
                nivel,
                motivo,
            )
    out = {
        "abertura": data.get("abertura"),
        "fecho": data.get("fecho"),
        "ausentes": data.get("ausentes") or None,  # 3 pilares que a IA não menciona
        "ausentes_frase": data.get("ausentes_frase"),
        "leitura_topo": data.get("leitura_topo"),  # leitura da ferida individual (P7)
        "corrente": data.get("corrente_nucleo") or {},  # {nivel: frase-núcleo 1 linha}
        "corrente_ancorado": corrente_ancorado,  # 6b: {nivel: frase ancorada validada}
    }
    with db_session() as s:
        row = (
            s.query(RelatorioCache)
            .filter_by(empresa_id=empresa_id, escopo_hash="empresa", secao="parecer_sintese")
            .first()
        )
        if row is None:
            row = RelatorioCache(
                empresa_id=empresa_id, escopo_hash="empresa", secao="parecer_sintese"
            )
            s.add(row)
        row.conteudo_json = json.dumps(out, ensure_ascii=False)
        row.dados_hash = fhash
        row.tokens_in = int(data.get("_in", 0) or 0)
        row.tokens_out = int(data.get("_out", 0) or 0)
        row.gerado_em = datetime.utcnow()  # data do texto atual, não da 1ª síntese
    return out


def _dispersao(agg: Dict[str, Dict[str, Any]], gargalo_nome: Optional[str]) -> Dict[str, Any]:
    """O achado da empresa SEM ferida: o dano espalhado. As posições abaixo do empate em
    QUALQUER volume (``posicoes_no_negativo``, a mesma lista que ancora a aba Perguntas), quanto
    somam e o total da base. ``elo_travado`` segue nomeado: não depende de haver ferida."""
    from src.api.painel import posicoes_no_negativo

    neg = posicoes_no_negativo(agg)
    return {
        "n": len(neg),
        "manifestacoes": sum(p["total"] for p in neg),
        "total": sum(a["total"] for a in agg.values()),
        "posicoes": [{"nome": p["nome"], "ratio": p["ratio"], "total": p["total"]} for p in neg],
        "elo_travado": gargalo_nome,
    }


def montar_dados(
    empresa_id: int, *, ag_id: Optional[int] = None, local_id: Optional[int] = None
) -> Optional[Dict[str, Any]]:
    """Agrega o Parecer (P1-P7 + P9). ``None`` se a empresa não existe."""
    from src.api.painel import NOME_SUBPILAR, criticos_sob_piso, ferida_de_agg
    from src.diagnostico.leituras import agregar_subpilares
    from src.models.empresa import Empresa
    from src.models.origem import OrigemAnalise
    from src.models.pesquisa import Pesquisa
    from src.pesquisa.confronto import gap_confronto
    from src.temas.tela_catalogo import generica_do_impresso
    from src.ui import _explorar_casos, _explorar_quadro, _explorar_reputacao_ia
    from src.utils.db import db_session

    now = datetime.utcnow()
    with db_session() as s:
        emp = s.get(Empresa, empresa_id)
        if emp is None:
            return None
        ato2_generica = generica_do_impresso(s, emp)
        empresa_nome = emp.nome
        essencia = {"missao": emp.missao, "visao": emp.visao, "valores": emp.valores}

        agg = agregar_subpilares(s, empresa_id)
        ra = _conc_ra(s, empresa_id)
        ra_ini, ra_fim = _janela_ra(s, empresa_id)  # período da coleta RA (do dado)
        # A FERIDA = subpilar de mais DETRATORES no AGREGADO (todas as fontes) — §7: não
        # tirar a espinha do peso de UMA fonte. Antes vinha do peso do ReclameAqui sozinho,
        # o que (a) deixava quem não tem RA SEM espinha (fer_sub None → peça genérica) e
        # (b) violava a trava do §7. A concentração RA vira UM sinal (concentracao_ra), não
        # o eleitor da ferida. Sem detrator em lugar nenhum → None (degrada p/ "Relação").
        ferida = ferida_de_agg(agg)  # régua canônica (grão subpilar) — sem 2ª cópia
        fer_sub = ferida["subpilar"] if ferida else None
        ferida_fontes = _ferida_por_fonte(s, empresa_id, fer_sub)
        casos = _explorar_casos(s, empresa_id).painel
        # Bug 2: a citação do funil é parametrizada pelo dado real — nada hardcoded,
        # e a lente segue o dado: se há resolvidos que SÓ compensam, conta-os; se
        # todo resolvido conserta a causa (sem_causa=0), a história verdadeira do
        # 23% está nos CLASSIFICADOS sem causa enfrentada. (regra: frase condicional
        # só renderiza o que o dado sustenta.)
        from src.models.caso import Caso as _Caso

        # 'nao_rastreado' NÃO é conduta (é artefato de coleta — caso caiu do fetch):
        # fica fora do funil, senão dilui a taxa_causa com casos que nunca julgamos.
        _classif = (
            s.query(_Caso)
            .filter(
                _Caso.empresa_id == empresa_id,
                _Caso.desfecho.isnot(None),
                _Caso.desfecho != "nao_rastreado",
            )
            .all()
        )
        _classif_total = len(_classif)
        _classif_com_causa = sum(1 for c in _classif if c.causa_resolvida)
        _classif_sem_causa = _classif_total - _classif_com_causa
        _resolvidos = [c for c in _classif if c.desfecho == "resolvido"]
        _res_total = len(_resolvidos)
        _res_com_causa = sum(1 for c in _resolvidos if c.causa_resolvida)
        _res_compensa = _res_total - _res_com_causa  # resolvidos que só compensaram

        # Bug 4: maturidade da base — % de casos com reclamação criada há > N dias.
        # Sem lastro temporal, a conduta (resolve/causa) não é julgada (só volume).
        from datetime import timedelta

        _idades = s.query(_Caso.criado_em_origem).filter(_Caso.empresa_id == empresa_id).all()
        _n_casos = len(_idades)
        _com_data = sum(1 for (dt,) in _idades if dt)
        _corte_mad = now - timedelta(days=MATURIDADE_CONFIG["dias"])
        _n_maduros = sum(1 for (dt,) in _idades if dt and dt <= _corte_mad)
        _maduros_pct = round(100 * _n_maduros / _n_casos) if _n_casos else 0
        # Imatura só quando HÁ datas e são majoritariamente recentes. Sem nenhuma
        # data conhecida não dá pra alegar 'coleta recente' → não suprime a conduta.
        _madura = _n_casos > 0 and (_com_data == 0 or _maduros_pct >= MATURIDADE_CONFIG["pct_min"])
        rep = _explorar_reputacao_ia(s, empresa_id)
        snap = getattr(rep, "snapshot", None) if getattr(rep, "tem_dado", False) else None
        quadro = _explorar_quadro(s, empresa_id, ag_id, local_id)

        # ── ORIGEM + confronto (por pesquisa) ──
        # A pesquisa do parecer é a que foi RODADA: âncora no CONFRONTO (tem
        # Respondente), pois é DELE que a ORIGEM deriva. Ancorar só na OrigemAnalise
        # deixava uma pesquisa nova com origem (mas sem confronto) esconder a
        # pesquisa completa → 'Sem confronto' no PDF. Fallbacks: origem, depois a
        # mais recente qualquer.
        from src.models.respondente import Respondente

        def _pesq_com(join_model):
            return (
                s.query(Pesquisa)
                .join(join_model, join_model.pesquisa_id == Pesquisa.id)
                .filter(Pesquisa.empresa_id == empresa_id)
                .order_by(Pesquisa.id.desc())
                .first()
            )

        pesq = _pesq_com(Respondente) or _pesq_com(OrigemAnalise)
        if pesq is None:
            pesq = (
                s.query(Pesquisa)
                .filter(Pesquisa.empresa_id == empresa_id)
                .order_by(Pesquisa.id.desc())
                .first()
            )
        analises, gaps = [], None
        if pesq is not None:
            analises = s.query(OrigemAnalise).filter(OrigemAnalise.pesquisa_id == pesq.id).all()
            gaps = gap_confronto(s, pesq.id)
        corrente = _corrente(analises, NOME_SUBPILAR)
        citacoes = _citacoes(s, empresa_id)
        ato4 = _ato4(s, empresa_id, empresa_nome)

    # ── monta a forma editorial (fora da sessão) ──
    # Gargalo sequencial (§7): o elo que trava a sequência P→D→Pa→A. DISTINTO da ferida-RA
    # (dor mais concentrada numa fonte). Anota o Ato 3; a injeção nos facts do LLM + a
    # reescrita do prompt são o passo 2 (pago). None = nada travado.
    from src.api.painel import (
        NOME_PILAR,
        PILAR_DE_SUBPILAR,
        SUBPILARES_ORDEM,
        gargalo_sequencial,
    )

    _metodo_total = len(SUBPILARES_ORDEM)  # 12 subpilares do método (item 2: declarar recorte)
    _garg_cod = gargalo_sequencial(agg) if agg else None
    _garg_nome = NOME_PILAR.get(_garg_cod, _garg_cod) if _garg_cod else None
    fer_sub = ferida["subpilar"] if ferida else None
    fer_agg = agg.get(fer_sub) if fer_sub else None
    encaminhamentos = list(getattr(snap, "encaminhamentos", []) or []) if snap else []
    n_enc = len(encaminhamentos)
    # ⚠️ CARD DA VITRINE — só CONCORRENTE conta como concorrente.
    # `len(encaminhamentos)` incluía Procon, consumidor.gov.br, Reclame Aqui e o SAC
    # do FABRICANTE. Medido na exec 28: 33 destinos, boa parte não é concorrência —
    # mandar o cliente ao SAC da própria marca não é perder o cliente para um rival.
    # {} (leitura anterior ao prompt v3, sem categoria) → None, e o card DECLARA que
    # não há categorização em vez de contar tudo (§9: nunca chutar para cima).
    _cats = dict(getattr(snap, "encaminhamentos_categorias", {}) or {}) if snap else {}
    n_concorrentes = len(_cats.get("concorrentes", [])) if _cats else None

    def _defas(cat):
        if not getattr(rep, "defasagem", None):
            return []
        return [
            NOME_SUBPILAR.get(x.get("subpilar"), x.get("subpilar"))
            for x in rep.defasagem
            if x.get("defasagem") == cat
        ]

    doura, ecoa = _defas("ia_otimista"), _defas("ia_atrasada")
    # ⚠️ §6.22 fatia 3 — a defasagem NÃO é medida no grão entidade (a 'avaliacao' não
    # é perguntada). `_defas` devolveria [] igual ao caso "medida e sem defasagem" —
    # o colapso falsy do §6.21.0 de novo. Este flag separa os dois, e o impresso
    # DECLARA em vez de imprimir a frase fixa sobre algo que ninguém mediu.
    defasagem_nao_medida = bool(getattr(rep, "defasagem_nao_medida", False))
    div = getattr(rep, "divergencia", None)

    # Ponto cego vs consciência — a DIREÇÃO importa (o confronto.py já a calcula).
    # Otimismo: promotor > conversivel > detrator. PONTO CEGO = o time vê MELHOR que
    # o cliente (superestima → não vê a dor), OU cliente detrator + time sem sinal
    # (confronto rotula categoria='ponto_cego'). CONSCIÊNCIA = o time vê PIOR
    # (subestima → já sabe da dor). NUNCA chamar 'ponto cego' o que é consciência.
    # Ancora no subpilar da ferida/ruptura ORIGEM (a espinha do parecer), não numa
    # divergência solta. Só None (→ 'Sem confronto') se não houver nenhuma das duas.
    def _tipo_gap(g):
        if g.get("estado") == "gap":
            d = (g.get("gap") or {}).get("direcao")
            return (
                "ponto_cego" if d == "superestima" else "consciencia" if d == "subestima" else None
            )
        return "ponto_cego" if g.get("categoria") == "ponto_cego" else None

    _cands = [(g, t) for g in (gaps or []) if (t := _tipo_gap(g))]

    def _pick(pred):
        return next((c for c in _cands if pred(c)), None)

    _sel = (
        _pick(lambda c: c[1] == "ponto_cego" and c[0]["subpilar"] == fer_sub)
        or _pick(lambda c: c[1] == "ponto_cego")
        or _pick(lambda c: c[1] == "consciencia" and c[0]["subpilar"] == fer_sub)
        or _pick(lambda c: c[1] == "consciencia")
    )
    ponto_cego = None
    if _sel is not None:
        _g, _tipo = _sel
        col = _g.get("colaborador") or {}
        cli = _g.get("cliente") or {}
        ponto_cego = {
            "tipo": _tipo,  # 'ponto_cego' (time otimista) | 'consciencia' (time severo)
            "subpilar_nome": _g["nome"],
            "time_val": _VAL_LABEL.get(col.get("valencia_dominante")),  # None se so_cliente
            "time_nota": col.get("nota_media"),  # pode ser None → o P5 omite a nota
            "cliente_val": _VAL_LABEL.get(cli.get("valencia_dominante")),
            "frase": (
                "ponto cego — o time não vê a dor que o cliente vive"
                if _tipo == "ponto_cego"
                else "consciência — o time já vê a dor; falta agir"
            ),
        }

    prof_nivel = corrente["elos"]
    ruptura = next((e for e in corrente["elos"] if e["estado"] == "ruptura"), None)
    _tem_origem = ruptura is not None  # bug 2: sem ORIGEM não afirmar ruptura

    # Bug 1: manchete do ATO 2 parametrizada pelo dado (não 'Responde-se tudo' fixo).
    # Base imatura → manchete de maturação (não julga a conduta).
    _resp_pct = casos.taxa_resposta or 0
    _causa_pct = casos.taxa_causa or 0
    # ⚠️ §9/§10 — ZERO casos RA é AUSÊNCIA DE BASE, não desempenho. Na 29 (28/out) o
    # impresso dizia 'responde 0%' a uma cooperativa que responde 100% no site do RA,
    # porque o RA dela nunca tinha sido coletado. Sem base: declara, não mede.
    _ra_sem_base = not (casos.total or 0)
    if _ra_sem_base:
        _manchete = {"l1": "Sem base", "l2": "no ReclameAqui."}
    elif not _madura:
        _manchete = {"l1": "A base ainda", "l2": "é recente."}
    else:
        _l1 = (
            "Responde-se tudo."
            if _resp_pct >= 85
            else "Responde-se à maioria." if _resp_pct >= 50 else "Responde-se pouco."
        )
        _l2 = (
            "Conserta-se pouco."
            if _causa_pct <= 35
            else "Conserta-se em parte." if _causa_pct <= 70 else "Conserta-se de fato."
        )
        _manchete = {"l1": _l1, "l2": _l2}

    from src.api.painel import posicao_mais_fina

    _estado = "ferida" if ferida else ("sem_ferida" if posicao_mais_fina(agg) else "sem_base")
    d_out = {
        "gerado_em": now,
        # Estado da ferida. ``sem_base`` é bloqueado (``bloquear_parecer_sem_ferida``);
        # ``sem_ferida`` é OUTRO achado — o dano espalhado — e tem manchete e leitura próprias.
        "ferida_estado": _estado,
        "dispersao": _dispersao(agg, _garg_nome) if _estado == "sem_ferida" else None,
        "empresa_nome": empresa_nome,
        "subtitulo": f"Diagnóstico do Capital Relacional · {empresa_nome} · "
        f"{_MESES[para_brasilia(now).month]} {para_brasilia(now).year}",
        "tese": {
            "subpilar_nome": ferida["nome"] if ferida else "Relação",
            # Marcar, não cortar (29/out): crítico que a base fina impede de eleger. Só exibição
            # — fora dos facts do modelo, para não mudar o hash da síntese de quem não muda.
            "criticos_sob_piso": criticos_sob_piso(agg) if agg else [],
            # Quebra por fonte da FERIDA — alimenta os facts e a regra do prompt.
            "ferida_fontes": ferida_fontes,
            "voz": {
                "pct": (
                    round(100 * ra["por_sub"].get(fer_sub, 0) / ra["total"])
                    if (fer_sub and ra["total"])
                    else 0
                ),
                "n": ra["por_sub"].get(fer_sub, 0) if fer_sub else 0,
                "total": ra["total"],
                # Janela da coleta RA (derivada de Caso.criado_em_origem) — declara o
                # período ao lado do total. None quando não há caso RA com data.
                "janela_ini": ra_ini.strftime("%d/%m/%Y") if ra_ini else None,
                "janela_fim": ra_fim.strftime("%d/%m/%Y") if ra_fim else None,
                # ⚠️ REGRA: quando a camada de DADO formata, a de EXIBIÇÃO não formata —
                # e vice-versa. UMA fonte por decimal. Este campo saía daqui como
                # STRING já com vírgula (`f"{x:.2f}".replace(".", ",")`), o template
                # passou a aplicar `| virg`, e `virg("0,06")` faz `float("0,06")` →
                # ValueError → "—". O ratio 0,06 virou travessão em duas superfícies,
                # e a suíte passou porque asserção de TEXTO aceita placeholder.
                # O `else "—"` também sai: placeholder é decisão da exibição, não do
                # dado — foi ele que produziu o "— —" (o segundo é literal da frase).
                "ratio": fer_agg["ratio"] if fer_agg else None,
                "detratores": fer_agg["det"] if fer_agg else 0,
                "promotores": fer_agg["prom"] if fer_agg else 0,
            },
            "conduta": {
                "responde": casos.taxa_resposta or 0,
                "resolve": casos.taxa_resolucao or 0,
                "causa": casos.taxa_causa or 0,
            },
            "profundidade": {
                "nivel": ruptura["nivel"] if ruptura else None,  # None → P2 suprime a linha
                "frase": corrente["ruptura_frase"],
            },
            # `tem_sonda` governa o card inteiro; `n_concorrentes` é None quando a
            # leitura é anterior ao v3 (sem categoria) — dois estados distintos, e o
            # template declara cada um. Nunca mais interpolar "—" dentro da frase.
            "vitrine": {
                "n_concorrentes": n_concorrentes,
                "categorizado": bool(_cats),
                "n_destinos": n_enc,
            },
        },
        # ⚠️ §6.21: houve SONDAGEM de IA? É pré-condição de toda afirmação sobre o que
        # as IAs respondem — o Ato 2 · Vitrine inteiro e a manchete do Ato 1. Antes
        # desta fatia a peça declarava "Sem sondagem de IA ainda" e, seis linhas
        # abaixo, concluía sobre a sonda inexistente (§9: ausência preenchida com
        # afirmação, num impresso que vai ao cliente).
        # ⚠️ ESCOPO DECLARADO: isto cobre "NUNCA SONDADO". NÃO cobre "sondado com
        # resultado vazio" — aí `tem_dado` é True, a página renderiza e as frases
        # FIXAS de `ato2c.doura/ecoa` seguem afirmando. A frente dona é a §6.21
        # (não-sondado × não-reconhecido), e há teste travando essa não-correção.
        "tem_sonda": bool(getattr(rep, "tem_dado", False)),
        "ato1": {
            "essencia": essencia,
            "ia_ecoam": None,  # editorial/curadoria → F2
            "ausentes": None,  # preenchido pela síntese (extrai de identidade_vs_essencia)
            "ausentes_frase": None,
            "resumo_modelos": list(getattr(snap, "resumo_modelos", []) or []) if snap else [],
            "identidade_ecoada": getattr(snap, "identidade_ecoada", None) if snap else None,
            "identidade_vs_essencia": (
                getattr(snap, "identidade_vs_essencia", None) if snap else None
            ),
        },
        "ato2a": {
            "manchete": _manchete,  # bug 1: parametrizada (ou 'base recente' se imatura)
            "sem_base": _ra_sem_base,  # zero casos RA → o Ato 2 declara, não imprime 0%
            "maturidade": {  # bug 4: gate — julga a conduta só com lastro temporal
                "madura": _madura,
                "maduros_pct": _maduros_pct,
                "dias": MATURIDADE_CONFIG["dias"],
                "n_casos": _n_casos,
            },
            "funil": {
                "responde": casos.taxa_resposta or 0,
                "resolve": casos.taxa_resolucao or 0,
                "causa": casos.taxa_causa or 0,
                # base de CADA degrau (denominadores distintos — item 5). O 46% é ÷ base
                # MADURA (o rótulo era "total" e mentia — parecer.py:5484 divide por
                # _maduros_resp): base_responde passa a ser a base madura real.
                "base_responde": casos.resp_base,
                "base_resolve": casos.n_avaliados,
                "base_causa": casos.n_classificados,
            },
            # Reconciliação DECLARADA dos denominadores (molde §4.51.3): identidades
            #   respondidas + nao_respondidas_maduras == maduros
            #   total == maduros + imaturos
            "reconciliacao": {
                "total": casos.total,
                "maduros": casos.resp_base,
                "imaturos": casos.total - casos.resp_base,
                "respondidas": casos.resp_num,
                "nao_respondidas_maduras": casos.resp_base - casos.resp_num,
                "avaliados": casos.n_avaliados,
            },
            # Número ou None — o template formata com `| virg(1)`. Era `else "—"`:
            # a MESMA bomba de :991, já armada e ainda invisível porque `virg("—")`
            # devolve "—" por acaso (cai no except). Trocar o literal de fallback
            # bastaria para expor. Ver :999.
            "nota_media": casos.nota_media,
            "n_avaliados": casos.n_avaliados,
            # citação parametrizada pela lente do dado (ver bloco acima):
            "compensa": {
                "resolvidos": _res_total,
                "resolvidos_com_causa": _res_com_causa,
                "sem_causa": _res_compensa,  # resolvidos que só compensaram
                "classif_total": _classif_total,
                "classif_sem_causa": _classif_sem_causa,  # classificados sem causa enfrentada
            },
            "desfechos": [
                {"label": _DESFECHO_LABEL.get(k, k), "n": v}
                for k, v in sorted((casos.desfechos or {}).items(), key=lambda kv: -kv[1])
            ],
            "citacoes": citacoes,
        },
        "ato2b": {
            "tem_origem": _tem_origem,  # bug 2: sem ORIGEM → P5 suprime corrente/ruptura
            "corrente": prof_nivel,
            "ruptura_frase": corrente["ruptura_frase"],
            # Dois referentes DISTINTOS, cada um com seu rótulo (bug do '98% vs 62%'):
            # det_pct = % de detratores DENTRO do subpilar (intensidade);
            # ra_pct = concentração das reclamações RA ENTRE subpilares (o 62% da tese).
            "concentracao": {
                "subpilar_nome": ferida["nome"] if ferida else "—",
                "det_pct": ferida["det_pct"] if ferida else 0,
                "det": ferida["det"] if ferida else 0,
                "total": ferida["total"] if ferida else 0,
                "ratio": fer_agg["ratio"] if fer_agg else None,  # número ou None (ver :999)
            },
            "gap": ponto_cego,
        },
        # "A voz, em detalhe": temas dominantes por valência + citação mascarada.
        # Base = todas as fontes com texto (bate com a P5); rating-only não temiza.
        "ato2_voz": _temas_voz(s, empresa_id),
        # Catálogo de rupturas (fatia 1c): a genérica nunca é eleita; vai no pé de cada coluna.
        "ato2_generica": ato2_generica,
        "ato2c": {
            # ⚠️ A população é INSATISFEITOS, não "consumidores". Trocar infla a
            # alegação — e com fonte citada ao lado, infla com aparência de lastro.
            "stat": {
                "pct": 45,
                "populacao": "dos consumidores insatisfeitos",
                "fonte": "BrightLocal LCRS 2026",
            },
            "encaminhamentos": encaminhamentos[:4],
            "n_extra": f"+{n_enc - 4} outros" if n_enc > 4 else None,
            # Consumido pelo template: com isto True, as duas colunas declaram.
            "defasagem_nao_medida": defasagem_nao_medida,
            "doura": {
                "subpilares": " e ".join(doura) if doura else None,
                "frase": "a IA vê promotor onde os casos públicos são detratores; "
                "a vitrine está descolada da experiência.",
            },
            "ecoa": {
                "subpilares": " e ".join(ecoa) if ecoa else None,
                "frase": "problemas que o cliente já mostra resolvidos.",
            },
            "divergencia": {
                "n": getattr(div, "n_discordam", 0) if div else 0,
                "total": len(getattr(div, "linhas", []) or []) if div else 0,  # cobertura da SONDA
                "metodo_total": _metodo_total,  # de 12 do método (item 2: recorte declarado)
                "frase": "quem pergunta a uma IA ouve outra empresa.",
            },
        },
        "ato3": {
            "topo": (
                _rung(quadro.faixas[0], _garg_cod)
                if quadro.tem_dado
                else {"frase": "", "subpilares": [], "leitura": None}
            ),
            "base": (
                _rung(quadro.faixas[1], _garg_cod)
                if quadro.tem_dado
                else {"frase": "", "subpilares": [], "leitura": None}
            ),
            "gargalo_nome": _garg_nome,  # None → sem elo travado (estado explícito)
            "ferida_no_gargalo": (
                fer_sub is not None
                and _garg_cod is not None
                and PILAR_DE_SUBPILAR.get(fer_sub) == _garg_cod
            ),
            "eixos_leitura": _eixos_leitura(
                fer_sub, (ferida["nome"] if ferida else None), _garg_cod, _garg_nome
            ),
        },
        "ato4": ato4,
        "sintese": None,  # preenchido pelo route via sintetizar_parecer (sob demanda)
    }
    # A dek conta INSTRUMENTOS distintos (derivado do dado), não linhas da tabela:
    # voz pública e conduta saem AMBAS do ReclameAqui e contam UMA vez. Ver
    # `leituras_independentes`. Calculado aqui porque depende do dict já montado.
    d_out["tese"]["leituras"] = leituras_independentes(d_out)
    return d_out
