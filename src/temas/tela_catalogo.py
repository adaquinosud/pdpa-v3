"""Exibição do catálogo de rupturas (fatia 1c, 29/11/2026): a tela mostra tudo, o impresso escolhe.

Contagem pela decisão do encaixe (``Verbatim.catalogo_destino``): é ela que diz linha, genérica,
"sem assunto" ou "não cabe", e o vínculo de catálogo é o espelho dela (mesmo número). Lado:
crítica = detrator → linhas de quebra; elogio = promotor → linhas de cumprimento. Conversível e
inativo não têm linha e ficam fora.

Base de cada lado = comentários com texto daquela posição e daquele tipo, no escopo e na janela.
Rodapé do lado: genérica, sem assunto, não cabe e ainda sem encaixe (reclassificado depois do
último encaixe), cada um com número e percentual sobre essa base.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional

from src.temas.catalogo import LINHAS, eh_generica

LADOS = (("detrator", "quebra", "crítica"), ("promotor", "cumprida", "elogio"))
EXEMPLOS_POR_LINHA = 2
EXEMPLO_MAX = 140


def _pct(n: int, base: int) -> int:
    return round(100 * n / base) if base else 0


def _consulta(s, empresa_id: int, agrupamento_id: Optional[int], corte):
    from src.models.local import Local
    from src.models.verbatim import Verbatim
    from src.temas.janela import filtro_janela

    q = s.query(
        Verbatim.id,
        Verbatim.subpilar,
        Verbatim.tipo,
        Verbatim.catalogo_destino,
        Verbatim.texto,
        Verbatim.data_criacao_original,
    ).filter(
        Verbatim.empresa_id == empresa_id,
        Verbatim.tem_texto.is_(True),
        Verbatim.tipo.in_(("detrator", "promotor")),
        Verbatim.subpilar.isnot(None),
    )
    if agrupamento_id is not None:
        q = q.join(Local, Local.id == Verbatim.local_id).filter(
            Local.agrupamento_id == agrupamento_id
        )
    clausula = filtro_janela(corte)
    if clausula is not None:
        q = q.filter(clausula)
    return q.all()


def _rodape(contagem: Dict[str, int], base: int) -> Dict[str, Any]:
    itens = {k: contagem.get(k, 0) for k in ("generica", "sem_assunto", "nao_cabe", "pendente")}
    return {"base": base, **{k: {"n": n, "pct": _pct(n, base)} for k, n in itens.items()}}


def montar_tela(
    s, empresa_id: int, agrupamento_id: Optional[int] = None, corte=None
) -> Dict[str, Any]:
    """Todas as posições, os dois lados, todas as linhas específicas (inclusive as zeradas, no fim)
    e o rodapé de cada lado. Devolve ``{posicoes: [...], linhas_total, linhas_com_comentario}``."""
    from src.api.painel import NOME_SUBPILAR, SUBPILARES_ORDEM
    from src.models.temas import Tema

    rows = _consulta(s, empresa_id, agrupamento_id, corte)
    tema_id = {
        c: i
        for c, i in s.query(Tema.codigo, Tema.id).filter(
            Tema.empresa_id == empresa_id, Tema.codigo.isnot(None), Tema.ativo.is_(True)
        )
    }
    texto_de = {c: t for c, _s, _l, t in LINHAS}
    generica_de = {(sub, lado): c for c, sub, lado, t in LINHAS if eh_generica(t)}

    base: Dict[tuple, int] = {}
    por_destino: Dict[tuple, Dict[str, int]] = {}
    exemplos: Dict[str, List[tuple]] = {}
    for _id, sub, tipo, destino, texto, data in rows:
        lado = dict((t, l_) for t, l_, _r in LADOS)[tipo]
        k = (sub, lado)
        base[k] = base.get(k, 0) + 1
        if destino is None:
            chave = "pendente"
        elif destino in ("sem_assunto", "nao_cabe"):
            chave = destino
        elif destino == generica_de.get(k):
            chave = "generica"
        else:
            chave = destino
            exemplos.setdefault(destino, []).append((data, texto or ""))
        por_destino.setdefault(k, {})
        por_destino[k][chave] = por_destino[k].get(chave, 0) + 1

    posicoes, total, com_coment = [], 0, 0
    for sub in SUBPILARES_ORDEM:
        lados = []
        for tipo, lado, rotulo in LADOS:
            k = (sub, lado)
            cont = por_destino.get(k, {})
            linhas = []
            for ordem, (c, s_, l_, t) in enumerate(LINHAS):
                if s_ != sub or l_ != lado or eh_generica(t):
                    continue
                n = cont.get(c, 0)
                ex = sorted(
                    exemplos.get(c, []),
                    key=lambda x: (x[0] is not None, x[0] or datetime.min),
                    reverse=True,
                )
                linhas.append(
                    {
                        "codigo": c,
                        "texto": texto_de[c],
                        "n": n,
                        "pct": _pct(n, base.get(k, 0)),
                        "tema_id": tema_id.get(c),
                        "exemplos": [x[1][:EXEMPLO_MAX] for x in ex[:EXEMPLOS_POR_LINHA]],
                        "_ordem": ordem,
                    }
                )
            linhas.sort(key=lambda x: (-x["n"], x["_ordem"]))
            total += len(linhas)
            com_coment += sum(1 for x in linhas if x["n"])
            lados.append(
                {
                    "tipo": tipo,
                    "lado": lado,
                    "rotulo": rotulo,
                    "linhas": linhas,
                    "rodape": _rodape(cont, base.get(k, 0)),
                    "generica_texto": texto_de.get(generica_de.get(k, "")),
                }
            )
        posicoes.append({"subpilar": sub, "nome": NOME_SUBPILAR[sub], "lados": lados})
    return {"posicoes": posicoes, "linhas_total": total, "linhas_com_comentario": com_coment}


def generica_por_tipo(s, empresa_id: int) -> Dict[str, Dict[str, int]]:
    """Para o impresso: quantos comentários de cada tipo foram só à linha genérica, sobre a base
    do tipo (críticas ou elogios com texto, todas as posições, sem janela — a mesma régua das
    listas do impresso). ``{"detrator": {"n", "base", "pct", "texto"}, "promotor": {...}}``."""
    from sqlalchemy import func

    from src.models.verbatim import Verbatim

    genericas = [c for c, _s, _l, t in LINHAS if eh_generica(t)]
    texto_do_lado = {l_: t for _c, _s, l_, t in LINHAS if eh_generica(t)}
    out = {}
    for tipo, lado, _r in LADOS:
        filtro = (
            Verbatim.empresa_id == empresa_id,
            Verbatim.tem_texto.is_(True),
            Verbatim.tipo == tipo,
            Verbatim.subpilar.isnot(None),
        )
        b = s.query(func.count(Verbatim.id)).filter(*filtro).scalar() or 0
        n = (
            s.query(func.count(Verbatim.id))
            .filter(*filtro, Verbatim.catalogo_destino.in_(genericas))
            .scalar()
            or 0
        )
        out[tipo] = {"n": n, "base": b, "pct": _pct(n, b), "texto": texto_do_lado.get(lado)}
    return out


def generica_do_impresso(s, emp) -> Optional[Dict[str, Dict[str, Any]]]:
    """Com o catálogo ligado, ``generica_por_tipo``; sem catálogo, ``None`` (o impresso segue
    como antes). Um só lugar decide, para o Parecer e o Diagnóstico Pontual."""
    if emp is None or not emp.temas_catalogo:
        return None
    return generica_por_tipo(s, emp.id)
