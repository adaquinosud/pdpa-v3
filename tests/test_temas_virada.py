"""Virada para o catálogo de rupturas (fatia 1b, 29/11/2026): simulação não chama o modelo;
virada completa reclassifica, liga a chave, inativa os agrupados (fora manual), encaixa e grava
o custo; as travas de cache e de gasto param SEM ligar a chave, e a próxima execução retoma."""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from src.classifier.classifier_v3 import ResultadoClassificacao
from src.models.custo_execucao import CustoExecucao
from src.models.empresa import Empresa
from src.models.temas import Tema, VerbatimTema
from src.models.usuario import Usuario
from src.models.verbatim import Verbatim
from src.temas import virada as V


def _empresa(client_loyall, sfx):
    e = client_loyall.post("/api/empresas/", json={"nome": f"EVir-{sfx}"}).get_json()
    a = client_loyall.post(f"/api/empresas/{e['id']}/agrupamentos", json={"nome": "G"}).get_json()
    loc = client_loyall.post(
        f"/api/empresas/{e['id']}/locais", json={"nome": "L", "agrupamento_id": a["id"]}
    ).get_json()
    f = client_loyall.post(
        f"/api/locais/{loc['id']}/fontes", json={"conector_tipo": "google", "url": f"ChIJ_v_{sfx}"}
    ).get_json()
    return e["id"], f["id"], loc["id"]


def _verb(db_session, eid, fid, lid, texto, sub="D1", tipo="detrator", versao="v3.3"):
    v = Verbatim(
        empresa_id=eid,
        fonte_id=fid,
        local_id=lid,
        texto=texto,
        data_criacao_original=datetime.utcnow() - timedelta(days=5),
        hash_dedup=f"h-{texto}-{datetime.utcnow().timestamp()}",
        subpilar=sub,
        tipo=tipo,
        tem_texto=True,
        prompt_versao=versao,
    )
    db_session.add(v)
    db_session.commit()
    return v.id


def _classificador(monkeypatch, custo, mapa=None):
    chamadas = []

    def _classificar(texto, **k):
        chamadas.append(texto)
        sub, tipo = (mapa or {}).get(texto, ("D1", "detrator"))
        return ResultadoClassificacao(
            subpilar=sub, tipo=tipo, confianca=0.9, justificativa="j", custo_usd=custo
        )

    monkeypatch.setattr("src.classifier.classifier_v3.classificar", _classificar)
    return chamadas


def _cliente_encaixe(monkeypatch, codigo_por_texto):
    def _create(**k):
        itens = json.loads(k["messages"][0]["content"])
        out = {
            "r": [
                {"id": i["id"], "linha": codigo_por_texto.get(i["texto"], "nao_cabe")}
                for i in itens
            ]
        }
        return SimpleNamespace(
            content=[SimpleNamespace(text=json.dumps(out))],
            usage=SimpleNamespace(input_tokens=400, output_tokens=30),
        )

    cli = MagicMock(spec=["messages"])
    cli.messages = MagicMock(spec=["create", "count_tokens"])
    cli.messages.create.side_effect = _create
    cli.messages.count_tokens.return_value = SimpleNamespace(input_tokens=100)
    monkeypatch.setattr("src.classifier.classifier_v3._get_client", lambda: cli)
    return cli


def test_simular_nao_chama_o_modelo_nem_grava(client_loyall, db_session, monkeypatch):
    eid, fid, lid = _empresa(client_loyall, "sim")
    _verb(db_session, eid, fid, lid, "não atendem o telefone")
    _verb(db_session, eid, fid, lid, "já na v3.4", versao="v3.4")  # fora: já está na atual
    cli = _cliente_encaixe(monkeypatch, {})
    m = V.simular(eid)
    assert m["reclassificar"] == 1 and m["encaixar"] == 2 and not m["ja_virou"]
    assert cli.messages.create.call_count == 0  # só count_tokens (grátis)
    db_session.expire_all()
    assert db_session.get(Empresa, eid).temas_catalogo is False


def test_virada_completa(client_loyall, db_session, monkeypatch):
    eid, fid, lid = _empresa(client_loyall, "ok")
    a = _verb(db_session, eid, fid, lid, "fiquei uma hora esperando na loja")
    b = _verb(db_session, eid, fid, lid, "não atendem o telefone")
    velho = Tema(empresa_id=eid, nome="demora no atendimento", slug="demora-no-atendimento")
    usuario = db_session.query(Usuario).first()
    manual = Tema(
        empresa_id=eid, nome="tema do cliente", slug="tema-do-cliente", criado_por=usuario.id
    )
    db_session.add_all([velho, manual])
    db_session.commit()
    db_session.add(
        VerbatimTema(verbatim_id=a, tema_id=velho.id, confianca=0.9, origem="llm", bucket_chave="x")
    )
    db_session.commit()
    _classificador(
        monkeypatch,
        0.002,
        {"fiquei uma hora esperando na loja": ("Pa1", "detrator")},  # quinta regra: era D1
    )
    _cliente_encaixe(
        monkeypatch,
        {"fiquei uma hora esperando na loja": "Pa1-Q2", "não atendem o telefone": "D1-Q1"},
    )

    res = V.executar(eid, limite_usd=1.0, rodar_pos_coleta=False)

    assert res["reclassificacao"]["feitos"] == 2 and res["reclassificacao"]["mudaram"] == 1
    db_session.expire_all()
    assert db_session.get(Empresa, eid).temas_catalogo is True
    assert {v.prompt_versao for v in db_session.query(Verbatim).filter_by(empresa_id=eid)} == {
        "v3.4"
    }
    assert db_session.get(Tema, velho.id).ativo is False  # inativado, não apagado
    assert db_session.get(Tema, manual.id).ativo is True  # criado à mão: fica
    assert db_session.get(Verbatim, a).catalogo_destino == "Pa1-Q2"
    assert db_session.get(Verbatim, b).catalogo_destino == "D1-Q1"
    assert res["encaixe"]["encaixados"] == 2
    (linha,) = (
        db_session.query(CustoExecucao).filter_by(empresa_id=eid, origem="virada_catalogo").all()
    )
    partes = {p["componente"]: p for p in json.loads(linha.partes_json)}
    assert partes["reclassificacao_v34"]["natureza"] == "medido"
    assert abs(partes["reclassificacao_v34"]["usd"] - 0.004) < 1e-9
    assert partes["encaixe_catalogo"]["tokens_in"] == 800


def test_virada_recalcula_a_serie_mensal(client_loyall, db_session, monkeypatch):
    """A série gravada antes da virada fica velha: o incremental só refaz mês com coleta nova
    ou reclassificação manual, e a virada não marca nenhuma das duas (29/11)."""
    from src.anomalias.ratios import recomputar_ratios_mensais
    from src.models.anomalia import RatioMensal

    eid, fid, lid = _empresa(client_loyall, "serie")
    _verb(db_session, eid, fid, lid, "fiquei uma hora esperando na loja")
    _verb(db_session, eid, fid, lid, "não atendem o telefone")
    recomputar_ratios_mensais(eid)  # série de antes: os dois em D1

    def _serie():
        db_session.expire_all()
        return {
            r.subpilar: r.detrator for r in db_session.query(RatioMensal).filter_by(empresa_id=eid)
        }

    assert _serie() == {"D1": 2}
    _classificador(monkeypatch, 0.002, {"fiquei uma hora esperando na loja": ("Pa1", "detrator")})
    _cliente_encaixe(monkeypatch, {})

    res = V.executar(eid, limite_usd=1.0, rodar_pos_coleta=False)

    assert _serie() == {"D1": 1, "Pa1": 1}
    assert res["ratios_mensais"] > 0


def test_trava_de_cache_para_sem_ligar_a_chave_e_retoma(client_loyall, db_session, monkeypatch):
    eid, fid, lid = _empresa(client_loyall, "cache")
    for i in range(7):
        _verb(db_session, eid, fid, lid, f"comentário {i}")
    _classificador(monkeypatch, 0.02)  # sem cache: bem acima do limiar
    with pytest.raises(V.ViradaParada, match="cache"):
        V.executar(eid, limite_usd=5.0, rodar_pos_coleta=False)
    db_session.expire_all()
    assert db_session.get(Empresa, eid).temas_catalogo is False
    assert len(V.alvos_reclassificacao(eid)) == 7 - V.CHAMADAS_PARA_JULGAR_CACHE  # o feito ficou

    _classificador(monkeypatch, 0.002)  # cache voltou
    _cliente_encaixe(monkeypatch, {})
    V.executar(eid, limite_usd=5.0, rodar_pos_coleta=False)
    db_session.expire_all()
    assert (
        V.alvos_reclassificacao(eid) == [] and db_session.get(Empresa, eid).temas_catalogo is True
    )


def test_trava_de_gasto_para_sem_ligar_a_chave(client_loyall, db_session, monkeypatch):
    eid, fid, lid = _empresa(client_loyall, "gasto")
    for i in range(4):
        _verb(db_session, eid, fid, lid, f"texto {i}")
    chamadas = _classificador(monkeypatch, 0.003)
    with pytest.raises(V.ViradaParada, match="limite de gasto"):
        V.executar(eid, limite_usd=0.006, rodar_pos_coleta=False)
    assert len(chamadas) == 2
    db_session.expire_all()
    assert db_session.get(Empresa, eid).temas_catalogo is False


def test_comando_simula_por_padrao_e_exige_limite_para_executar(
    client_loyall, db_session, monkeypatch
):
    from flask import current_app

    eid, fid, lid = _empresa(client_loyall, "cli")
    _verb(db_session, eid, fid, lid, "não atendem o telefone")
    cli = _cliente_encaixe(monkeypatch, {})
    runner = current_app.test_cli_runner()
    r = runner.invoke(args=["temas-virada-catalogo", "--empresa", str(eid)])
    assert (
        r.exit_code == 0 and "SIMULAÇÃO" in r.output and "reclassificar 1 comentários" in r.output
    )
    assert cli.messages.create.call_count == 0
    r2 = runner.invoke(args=["temas-virada-catalogo", "--empresa", str(eid), "--executar"])
    assert r2.exit_code == 1 and "exige --limite-usd" in r2.output
    db_session.expire_all()
    assert db_session.get(Empresa, eid).temas_catalogo is False


def test_comando_simula_numa_thread_sem_requisicao(client_loyall, db_session, monkeypatch):
    """O comando roda no Shell, sem requisição aberta: o fixture client_loyall deixa uma aberta
    e esconderia erro de contexto (lição de 21/11). Roda numa thread nova."""
    import threading

    from flask import current_app

    eid, fid, lid = _empresa(client_loyall, "thr")
    _verb(db_session, eid, fid, lid, "não atendem o telefone")
    _cliente_encaixe(monkeypatch, {})
    app = current_app._get_current_object()
    saida = {}

    def _roda():
        with app.app_context():
            saida["r"] = app.test_cli_runner().invoke(
                args=["temas-virada-catalogo", "--empresa", str(eid)]
            )

    t = threading.Thread(target=_roda)
    t.start()
    t.join()
    assert saida["r"].exit_code == 0, saida["r"].output
    assert "SIMULAÇÃO" in saida["r"].output
