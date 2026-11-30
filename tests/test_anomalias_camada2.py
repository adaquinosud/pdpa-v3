"""Tests do Monitoramento ML CP-4: Camada 2 (temas — trend + diff + anti-relabel)."""

from __future__ import annotations

from datetime import datetime

import numpy as np

from src.anomalias.camada2 import (
    _detectar_diff,
    _detectar_trend,
    _fuzzy_relabel,
    snapshot_temas,
)
from src.models.anomalia import TemaSnapshot
from src.models.temas import Tema, VerbatimTema
from src.models.verbatim import Verbatim


def _ctx(client_loyall, sfx):
    e = client_loyall.post("/api/empresas/", json={"nome": f"EC2-{sfx}"}).get_json()
    a = client_loyall.post(f"/api/empresas/{e['id']}/agrupamentos", json={"nome": "G"}).get_json()
    loc = client_loyall.post(
        f"/api/empresas/{e['id']}/locais", json={"nome": "L", "agrupamento_id": a["id"]}
    ).get_json()
    f = client_loyall.post(
        f"/api/locais/{loc['id']}/fontes", json={"conector_tipo": "google", "url": f"ChIJ_c2_{sfx}"}
    ).get_json()
    return e, a, loc, f


def _vec(vals):
    return np.array(vals, dtype=np.float32).tobytes()


def test_fuzzy_relabel():
    a = _vec([1, 0, 0, 0])
    perto = _vec([0.98, 0.1, 0, 0])  # cosine ~0.995
    longe = _vec([0, 1, 0, 0])  # ortogonal
    assert _fuzzy_relabel(perto, [a]) is True  # re-rotulagem
    assert _fuzzy_relabel(longe, [a]) is False  # genuinamente diferente
    assert _fuzzy_relabel(None, [a]) is False
    assert _fuzzy_relabel(a, []) is False


def test_trend_tema_detrator_em_alta(client_loyall, db_session):
    e, a, loc, f = _ctx(client_loyall, "tr")
    t = Tema(empresa_id=e["id"], nome="demora bagagem", slug="demora-bagagem")
    db_session.add(t)
    db_session.commit()
    # série: jan=2, fev=2, mar=10 (spike) — todos detrator
    plano = {"2026-01": 2, "2026-02": 2, "2026-03": 10}
    for mes, qtd in plano.items():
        for i in range(qtd):
            v = Verbatim(
                empresa_id=e["id"],
                fonte_id=f["id"],
                local_id=loc["id"],
                texto=f"{mes}-{i}",
                data_criacao_original=datetime.fromisoformat(f"{mes}-15"),
                hash_dedup=f"h{mes}{i}-{datetime.utcnow().timestamp()}",
                subpilar="D2",
                tipo="detrator",
                tem_texto=True,
            )
            db_session.add(v)
            db_session.flush()
            db_session.add(
                VerbatimTema(
                    verbatim_id=v.id,
                    tema_id=t.id,
                    confianca=0.9,
                    origem="llm",
                    bucket_chave=f"{a['id']}:D2:detrator",
                )
            )
    db_session.commit()

    anoms = _detectar_trend(e["id"], db_session)
    assert len(anoms) == 1
    an = anoms[0]
    assert an["tipo"] == "tema" and an["tema_id"] == t.id
    assert an["direcao"] == "negativa"  # detrator em alta
    assert an["magnitude"] == 8.0  # 10 - média(2,2)
    assert an["severidade"] in ("critico", "atencao")


def test_snapshot_temas_grava_company_e_agrupamento(client_loyall, db_session):
    e, a, loc, f = _ctx(client_loyall, "sn")
    t = Tema(empresa_id=e["id"], nome="fila", slug="fila")
    db_session.add(t)
    db_session.commit()
    # régua live (= telas): 7 verbatins D1/detrator vinculados ao tema "fila".
    for i in range(7):
        v = Verbatim(
            empresa_id=e["id"],
            fonte_id=f["id"],
            local_id=loc["id"],
            texto=f"fila-{i}",
            data_criacao_original=datetime(2026, 1, 15),
            hash_dedup=f"hfila{i}-{datetime.utcnow().timestamp()}",
            subpilar="D1",
            tipo="detrator",
            tem_texto=True,
        )
        db_session.add(v)
        db_session.flush()
        db_session.add(VerbatimTema(verbatim_id=v.id, tema_id=t.id, confianca=0.9, origem="llm"))
    db_session.commit()
    snapshot_temas(e["id"], periodo="2026-05")
    rows = (
        db_session.query(TemaSnapshot)
        .filter_by(empresa_id=e["id"], periodo="2026-05", tema_slug="fila")
        .all()
    )
    # 1 company-wide (ag NULL) + 1 por agrupamento
    company = [r for r in rows if r.agrupamento_id is None]
    assert len(company) == 1 and company[0].volume == 7 and company[0].detrator == 7


def test_diff_emergencia_com_anti_relabel(client_loyall, db_session):
    e, a, loc, f = _ctx(client_loyall, "df")
    vA = _vec([1, 0, 0, 0])

    def _snap(per, slug, label, vol, centro):
        db_session.add(
            TemaSnapshot(
                empresa_id=e["id"],
                periodo=per,
                tema_slug=slug,
                tema_label=label,
                agrupamento_id=None,
                volume=vol,
                detrator=vol,
                centroide=centro,
            )
        )

    def _mencoes(nome, slug, n):
        """Tema ativo com ``n`` menções escritas no mês atual (2026-02), vínculo com bucket."""
        tm = Tema(empresa_id=e["id"], nome=nome, slug=slug)
        db_session.add(tm)
        db_session.flush()
        for i in range(n):
            v = Verbatim(
                empresa_id=e["id"],
                fonte_id=f["id"],
                local_id=loc["id"],
                texto=f"{slug}-{i}",
                data_criacao_original=datetime(2026, 2, 10),
                hash_dedup=f"hm{slug}{i}-{datetime.utcnow().timestamp()}",
                subpilar="D1",
                tipo="detrator",
                tem_texto=True,
            )
            db_session.add(v)
            db_session.flush()
            db_session.add(
                VerbatimTema(
                    verbatim_id=v.id,
                    tema_id=tm.id,
                    confianca=0.9,
                    origem="llm",
                    bucket_chave=f"{a['id']}:D1:detrator",
                )
            )

    # "fila nova" tem 3 menções no mês (= piso do trend); "pinga" é nome novo com 1 só.
    _mencoes("fila nova", "fila-nova", 3)
    _mencoes("pinga", "pinga", 1)
    # a re-rotulagem também tem menções: o que a barra é o cosseno, não o piso
    _mencoes("demora no atendimento", "demora-no-atendimento", 3)
    _snap("2026-02", "pinga", "pinga", 1, _vec([0, 0, 1, 0]))
    # anterior: tema "demora" (centróide vA)
    _snap("2026-01", "demora", "demora", 10, vA)
    # atual: "fila-nova" (genuinamente novo, ortogonal) + "demora-no-atendimento"
    # (re-rotulagem de "demora": centróide quase igual a vA → NÃO é novo)
    _snap("2026-02", "fila-nova", "fila nova", 8, _vec([0, 1, 0, 0]))
    _snap("2026-02", "demora-no-atendimento", "demora no atendimento", 9, _vec([0.98, 0.1, 0, 0]))
    db_session.commit()

    anoms = _detectar_diff(e["id"], "2026-02", "2026-01", db_session)
    chaves = [an["chave"] for an in anoms]
    # "fila nova" emerge; "demora no atendimento" é re-rotulagem → NÃO emerge;
    # "demora" sumiu (vol 10 >= 5) → resolução
    assert any("tema novo: fila nova" in c for c in chaves)
    # nome novo com 1 menção no mês é rótulo, não nascimento (piso do trend, 14/11)
    assert not any("tema novo: pinga" in c for c in chaves)
    assert not any("demora no atendimento" in c for c in chaves)
    assert any("tema sumiu: demora" in c for c in chaves)


def test_diff_na_virada_para_o_catalogo_nao_dispara(client_loyall, db_session):
    """Virada para o catálogo de rupturas: a foto anterior tem temas agrupados, a atual tem as
    linhas. Nada "nasceu" nem "sumiu" — mudou a régua. Sem anomalia nesse par; no par seguinte
    (catálogo × catálogo) a comparação volta a valer."""
    from src.temas.catalogo import LINHAS
    from src.temas.slug import slugify

    e, a, loc, f = _ctx(client_loyall, "vir")
    linha = next(t for _c, s, l_, t in LINHAS if s == "D1" and l_ == "quebra")
    outra = next(t for _c, s, l_, t in LINHAS if s == "Pa1" and l_ == "quebra")

    def _snap(per, label, vol):
        db_session.add(
            TemaSnapshot(
                empresa_id=e["id"],
                periodo=per,
                tema_slug=slugify(label),
                tema_label=label,
                agrupamento_id=None,
                volume=vol,
                detrator=vol,
            )
        )

    _snap("2026-01", "demora no telefone", 20)  # régua antiga
    _snap("2026-02", linha, 20)  # régua nova
    _snap("2026-02", outra, 9)
    _snap("2026-03", linha, 20)  # "outra" some no mês seguinte, com volume material
    db_session.commit()

    assert _detectar_diff(e["id"], "2026-02", "2026-01", db_session) == []  # troca de régua
    chaves = [x["chave"] for x in _detectar_diff(e["id"], "2026-03", "2026-02", db_session)]
    assert chaves == [f"tema sumiu: {outra}"]  # catálogo × catálogo volta a comparar


def test_diff_na_troca_de_linhas_do_catalogo_nao_dispara(client_loyall, db_session):
    """30/11: Pa1-Q2 aposentada, Pa1-Q7 no lugar. A linha que saiu não "sumiu" (não é resolução
    provável) e a que entrou não "nasceu". Sem anomalia nesse par; o par seguinte compara."""
    from src.temas.catalogo import APOSENTADOS, TEXTO
    from src.temas.slug import slugify

    e, a, loc, f = _ctx(client_loyall, "troca")

    def _snap(per, label, vol):
        db_session.add(
            TemaSnapshot(
                empresa_id=e["id"],
                periodo=per,
                tema_slug=slugify(label),
                tema_label=label,
                agrupamento_id=None,
                volume=vol,
                detrator=vol,
            )
        )

    fica = TEXTO["Pa1-Q1"]
    _snap("2026-11", APOSENTADOS["Pa1-Q2"], 29)
    _snap("2026-11", fica, 9)
    _snap("2026-12", TEXTO["Pa1-Q7"], 40)
    _snap("2026-12", fica, 9)
    _snap("2027-01", TEXTO["Pa1-Q7"], 40)  # "fica" some no mês seguinte, com volume material
    db_session.commit()

    assert _detectar_diff(e["id"], "2026-12", "2026-11", db_session) == []
    chaves = [x["chave"] for x in _detectar_diff(e["id"], "2027-01", "2026-12", db_session)]
    assert chaves == [f"tema sumiu: {fica}"]
