"""Vínculo vivo (29/11/2026): tema inativado na virada para o catálogo fica no banco com os
vínculos dele. Quem lê ``VerbatimTema`` conta só o vínculo de tema ATIVO (``vinculo_vivo``).
Cada teste tem um tema antigo inativo com mais vínculos que o do catálogo: sem o filtro, o
antigo aparece.

SEM TESTE PRÓPRIO (entraram no mesmo PR por serem a mesma condição): ``_labels_no_agrupamento``
(src/ui/__init__.py, bloco de transversais), ``_contexto_labels`` (src/temas/acao.py) e o
``apenas_novos`` da reextração (src/app.py ``temas-extrair`` e src/api/temas.py). Quem mexer ali
escreve o teste antes."""

from __future__ import annotations

from datetime import datetime

from src.models.importacao import ImportacaoLote
from src.models.temas import Tema, VerbatimTema
from src.models.verbatim import Verbatim

DATA = datetime(2026, 8, 15)  # 3º trimestre de 2026


def _cenario(client_loyall, db_session, sfx):
    """3 críticas de Pa1: as 3 ligadas ao tema antigo (inativo), 1 ligada à linha do catálogo."""
    e = client_loyall.post("/api/empresas/", json={"nome": f"EViv-{sfx}"}).get_json()
    a = client_loyall.post(f"/api/empresas/{e['id']}/agrupamentos", json={"nome": "G"}).get_json()
    loc = client_loyall.post(
        f"/api/empresas/{e['id']}/locais", json={"nome": "L", "agrupamento_id": a["id"]}
    ).get_json()
    f = client_loyall.post(
        f"/api/locais/{loc['id']}/fontes",
        json={"conector_tipo": "google", "url": f"ChIJ_viv_{sfx}"},
    ).get_json()
    eid = e["id"]
    vs = []
    for i in range(3):
        v = Verbatim(
            empresa_id=eid,
            fonte_id=f["id"],
            local_id=loc["id"],
            texto=f"fiquei esperando {i}",
            data_criacao_original=DATA,
            hash_dedup=f"viv-{sfx}-{i}",
            subpilar="Pa1",
            tipo="detrator",
            tem_texto=True,
        )
        db_session.add(v)
        vs.append(v)
    velho = Tema(empresa_id=eid, nome="demora no atendimento", slug="demora", ativo=False)
    linha = Tema(
        empresa_id=eid,
        nome="Tinha gente disponível e nenhuma delas veio até você.",
        slug="pa1-q2",
        codigo="Pa1-Q2",
        subpilar="Pa1",
        lado="quebra",
    )
    db_session.add_all([velho, linha])
    db_session.commit()
    for v in vs:
        db_session.add(
            VerbatimTema(verbatim_id=v.id, tema_id=velho.id, confianca=0.9, origem="llm")
        )
    db_session.add(
        VerbatimTema(verbatim_id=vs[0].id, tema_id=linha.id, confianca=1.0, origem="catalogo")
    )
    db_session.commit()
    return eid, vs, velho, linha


def test_tema_dominante_do_trimestre_ignora_tema_inativo(client_loyall, db_session):
    from src.api.painel import _tema_dominante_periodo

    eid, _vs, _velho, linha = _cenario(client_loyall, db_session, "dom")
    dom = _tema_dominante_periodo(db_session, eid, "Pa", 2026, 3, None, None)
    assert dom is not None and dom["nome"] == linha.nome


def test_lista_sem_tema_conta_quem_so_tem_tema_inativo(client_loyall, db_session):
    eid, vs, _velho, _linha = _cenario(client_loyall, db_session, "sem")
    r = client_loyall.get(f"/api/empresas/{eid}/verbatins?subpilar=Pa1&sem_tema=1").get_json()
    assert {v["id"] for v in r["verbatins"]} == {vs[1].id, vs[2].id}


def test_leitura_de_anomalia_nao_le_vinculo_de_tema_inativo(client_loyall, db_session):
    from src.anomalias.editorial import _recencia_e_exemplos, montar_payload_tema

    eid, _vs, velho, _linha = _cenario(client_loyall, db_session, "edi")
    rec, exemplos = _recencia_e_exemplos(db_session, eid, velho.id)
    assert sum(rec.values()) == 0 and exemplos == []
    payload = montar_payload_tema(
        db_session,
        eid,
        {"tipo": "tema", "tema_id": velho.id, "chave": "tema:demora", "direcao": "negativa"},
    )
    assert "3" not in (payload.get("o_que_mudou") or "")  # a série dos 3 vínculos antigos


def test_resumo_do_lote_nao_conta_tema_inativo(client_loyall, db_session):
    from src.importacao.desfazer import resumo_lote

    eid, vs, _velho, _linha = _cenario(client_loyall, db_session, "lote")
    lote = ImportacaoLote(empresa_id=eid, tipo="verbatins", arquivo_nome="x")
    db_session.add(lote)
    db_session.flush()
    for v in vs:
        v.import_lote_id = lote.id
    db_session.commit()
    assert resumo_lote(db_session, lote.id)["temas_afetados"] == 1
