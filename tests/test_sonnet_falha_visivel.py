"""A segunda opinião do classificador falha VISÍVEL, nunca em silêncio (05/12/2026).

Origem: com o Sonnet 4.5 aposentado (30/11/2026), o resgate e a escalada recebiam 404. No resgate
o erro propagava e a pós-coleta deixava o comentário NULL sem marca, retentando a cada rodada
(caso 70227, São Lourenço). Na escalada, o ``except`` engolia o erro num WARNING e o comentário
ficava com a resposta do Haiku abaixo do limiar.

Cobre os dois caminhos do mesmo defeito: em série (``classificar``) e em lote (passe 2 Sonnet).
Zero chamada real: fronteira mockada (``_classificar_com_modelo`` / client da Batch API).
"""

from __future__ import annotations

import logging
from types import SimpleNamespace

import pytest

from src.classifier import classifier_v3
from src.classifier.classifier_v3 import HAIKU_MODEL, ResultadoClassificacao, classificar
from src.models.verbatim import Verbatim
from src.temas.pos_coleta import MARCADOR_FALHA_CLASSIFICACAO, classificar_pendentes
from tests.test_metrica_parse_fallback_apply import (
    _INVALIDO,
    FakeBatches,
    _client,
    _ctx,
    _entry,
    _forcar_passe2_batch,
    _gasto,
    _json,
    _verb,
)

SONNET = "claude-sonnet-4-6"


def _errored(vid, tipo):
    """Item ``errored`` da Batch API com o tipo de erro (forma do SDK: result.error.error.type)."""
    erro = SimpleNamespace(type="error", error=SimpleNamespace(type=tipo, message=tipo))
    return SimpleNamespace(
        custom_id=str(vid), result=SimpleNamespace(type="errored", error=erro, message=None)
    )


class Erro404(Exception):
    """Exceção genérica (não-SDK) para a escalada, onde o tipo não importa."""


def _resp(status):
    import httpx

    return httpx.Response(status, request=httpx.Request("POST", "https://api.anthropic.com"))


def _sdk_404():
    import anthropic

    return anthropic.NotFoundError("model not found", response=_resp(404), body=None)


def _sdk_400():
    import anthropic

    return anthropic.BadRequestError("bad request", response=_resp(400), body=None)


def _sdk_529():
    import anthropic

    return anthropic.APIStatusError("overloaded", response=_resp(529), body=None)


def _sdk_rede():
    import anthropic
    import httpx

    return anthropic.APIConnectionError(request=httpx.Request("POST", "https://api.anthropic.com"))


def _config():
    return SimpleNamespace(
        CLASSIFIER_ESCALATION_ENABLED=True,
        CLASSIFIER_ESCALATION_THRESHOLD=0.6,
        CLASSIFIER_MONTHLY_BUDGET_USD=50.0,
        CLASSIFIER_SONNET_MODEL=SONNET,
    )


@pytest.fixture
def _serie(monkeypatch):
    monkeypatch.setattr(classifier_v3, "_registrar_metrica", lambda **k: None)
    monkeypatch.setattr(classifier_v3, "_obter_gasto_mensal_sonnet", lambda: 0.0)
    monkeypatch.setattr(classifier_v3, "get_config", _config)

    def montar(haiku, sonnet):
        chamados = []

        def fake(system_blocks, user_msg, modelo):
            chamados.append(modelo)
            return (haiku if modelo == HAIKU_MODEL else sonnet)()

        monkeypatch.setattr(classifier_v3, "_classificar_com_modelo", fake)
        return chamados

    return montar


def _r(conf):
    return ResultadoClassificacao(
        subpilar="Pa1", tipo="promotor", confianca=conf, justificativa="ok", modelo=HAIKU_MODEL
    )


def _levanta(exc):
    def f():
        raise exc

    return f


# ── modelo: uma fonte só ────────────────────────────────────────────────────
def test_modelo_sonnet_vem_da_config(monkeypatch):
    monkeypatch.setattr(
        classifier_v3, "get_config", lambda: SimpleNamespace(CLASSIFIER_SONNET_MODEL="x-y")
    )
    assert classifier_v3.modelo_sonnet() == "x-y"


def test_chamador_usa_o_modelo_da_config(_serie):
    chamados = _serie(_levanta(ValueError("subpilar inválido")), lambda: (_r(0.9), 0.0, 0))
    classificar(texto="lugar agradável")
    assert chamados[-1] == SONNET


# ── resgate em série: permanente marca, passageiro volta para a fila ────────
_HAIKU_RECUSA = ValueError("subpilar inválido: 'conversivel'")


@pytest.mark.parametrize("erro", [_sdk_404, _sdk_400], ids=["404", "400"])
def test_resgate_erro_permanente_vira_valueerror_e_log(_serie, caplog, erro):
    _serie(_levanta(_HAIKU_RECUSA), _levanta(erro()))
    with caplog.at_level(logging.ERROR), pytest.raises(ValueError) as exc:
        classificar(texto="lugar agradável e come-se bem")
    assert "parse_fallback_sonnet_transporte" in str(exc.value)
    assert any("permanente, marca falha" in r.message for r in caplog.records)


@pytest.mark.parametrize(
    "erro",
    [_sdk_529, _sdk_rede, lambda: RuntimeError("Classificador falhou após 5 tentativas")],
    ids=["529", "rede", "retry-esgotado"],
)
def test_resgate_erro_passageiro_propaga_sem_virar_valueerror(_serie, caplog, erro):
    exc_esperada = erro()
    _serie(_levanta(_HAIKU_RECUSA), _levanta(exc_esperada))
    with caplog.at_level(logging.ERROR), pytest.raises(type(exc_esperada)) as exc:
        classificar(texto="lugar agradável e come-se bem")
    assert not isinstance(exc.value, ValueError)
    assert any("passageiro, volta para a fila" in r.message for r in caplog.records)


def test_erro_passageiro_classifica_cada_caso():
    p = classifier_v3._erro_passageiro
    assert not p(_sdk_404()) and not p(_sdk_400())
    assert p(_sdk_529()) and p(_sdk_rede()) and p(RuntimeError("x")) and p(Erro404("?"))


def test_erro_de_transporte_no_haiku_continua_nao_terminal(_serie):
    """Só o RESGATE muda: o Haiku cair na rede segue propagando (fila retenta)."""
    _serie(_levanta(_sdk_rede()), lambda: pytest.fail("não chega ao Sonnet"))
    with pytest.raises(type(_sdk_rede())):
        classificar(texto="qualquer")


# ── escalada em série: não é mais engolida ──────────────────────────────────
def test_escalada_que_falha_fica_registrada(_serie, caplog):
    _serie(lambda: (_r(0.4), 0.0, 0), _levanta(Erro404("404")))
    with caplog.at_level(logging.ERROR):
        r = classificar(texto="ok")
    assert r.modelo == HAIKU_MODEL and r.confianca == 0.4  # segue com o Haiku
    assert r.escalada_falhou == "Erro404"
    assert any("ESCALADA SONNET FALHOU" in x.message for x in caplog.records)


def test_escalada_que_da_certo_nao_marca_falha(_serie):
    _serie(lambda: (_r(0.4), 0.0, 0), lambda: (_r(0.9), 0.0, 0))
    assert classificar(texto="ok").escalada_falhou is None


# ── lote do passe 2: errored nunca em silêncio ──────────────────────────────
def test_lote_resgate_errored_vira_falha_marcada(client_loyall, db_session, monkeypatch, caplog):
    _forcar_passe2_batch(monkeypatch)
    _gasto(monkeypatch, 0.0)
    e, loc, f = _ctx(client_loyall, "err-r")
    v = _verb(db_session, e["id"], f["id"], loc["id"], "lugar agradável")
    fb = FakeBatches(
        entries_by_id={
            "batch_1": [_entry(v.id, "succeeded", _INVALIDO)],
            "batch_2": [_errored(v.id, "not_found_error")],
        }
    )
    monkeypatch.setattr("src.classifier.classifier_v3._get_client", lambda: _client(fb))
    with caplog.at_level(logging.ERROR):
        stats = classificar_pendentes(e["id"])
    assert stats["falhas"] == 1
    db_session.expire_all()
    assert db_session.get(Verbatim, v.id).prompt_versao == MARCADOR_FALHA_CLASSIFICACAO
    assert any("ESCALADA SONNET FALHOU" in x.message for x in caplog.records)


def test_lote_resgate_errored_passageiro_volta_para_a_fila(
    client_loyall, db_session, monkeypatch, caplog
):
    _forcar_passe2_batch(monkeypatch)
    _gasto(monkeypatch, 0.0)
    e, loc, f = _ctx(client_loyall, "err-p")
    v = _verb(db_session, e["id"], f["id"], loc["id"], "lugar agradável")
    fb = FakeBatches(
        entries_by_id={
            "batch_1": [_entry(v.id, "succeeded", _INVALIDO)],
            "batch_2": [_errored(v.id, "overloaded_error")],
        }
    )
    monkeypatch.setattr("src.classifier.classifier_v3._get_client", lambda: _client(fb))
    with caplog.at_level(logging.ERROR):
        classificar_pendentes(e["id"])
    db_session.expire_all()
    vv = db_session.get(Verbatim, v.id)
    assert vv.subpilar is None and vv.prompt_versao != MARCADOR_FALHA_CLASSIFICACAO
    assert any("overloaded_error" in x.message for x in caplog.records)


def test_lote_escalada_errored_fica_haiku_com_log(client_loyall, db_session, monkeypatch, caplog):
    _forcar_passe2_batch(monkeypatch)
    _gasto(monkeypatch, 0.0)
    e, loc, f = _ctx(client_loyall, "err-e")
    v = _verb(db_session, e["id"], f["id"], loc["id"], "gostei")
    fb = FakeBatches(
        entries_by_id={
            "batch_1": [_entry(v.id, "succeeded", _json("Pa1", "promotor", 0.3))],
            "batch_2": [_entry(v.id, "errored")],
        }
    )
    monkeypatch.setattr("src.classifier.classifier_v3._get_client", lambda: _client(fb))
    with caplog.at_level(logging.ERROR):
        stats = classificar_pendentes(e["id"])
    assert stats["classificados"] == 1
    db_session.expire_all()
    vv = db_session.get(Verbatim, v.id)
    assert vv.subpilar == "Pa1" and vv.confianca == pytest.approx(0.3)
    assert any("ESCALADA SONNET FALHOU" in x.message for x in caplog.records)


# ── ponta a ponta pela pós-coleta em série: o destino do comentário no banco ──
def _serie_pos_coleta(monkeypatch, erro_sonnet):
    monkeypatch.setenv("ANTHROPIC_BATCH_ENABLED", "false")
    monkeypatch.setattr(classifier_v3, "_registrar_metrica", lambda **k: None)
    monkeypatch.setattr(classifier_v3, "_obter_gasto_mensal_sonnet", lambda: 0.0)
    monkeypatch.setattr(classifier_v3, "get_config", _config)

    def fake(system_blocks, user_msg, modelo):
        if modelo == HAIKU_MODEL:
            raise ValueError("subpilar inválido: 'conversivel'")
        raise erro_sonnet

    monkeypatch.setattr(classifier_v3, "_classificar_com_modelo", fake)


def test_pos_coleta_resgate_passageiro_fica_null(client_loyall, db_session, monkeypatch):
    _serie_pos_coleta(monkeypatch, _sdk_529())
    e, loc, f = _ctx(client_loyall, "pc-p")
    v = _verb(db_session, e["id"], f["id"], loc["id"], "lugar agradável e come-se bem")
    classificar_pendentes(e["id"])
    db_session.expire_all()
    vv = db_session.get(Verbatim, v.id)
    assert vv.subpilar is None  # volta na próxima rodada
    assert vv.prompt_versao != MARCADOR_FALHA_CLASSIFICACAO


def test_pos_coleta_resgate_permanente_marca(client_loyall, db_session, monkeypatch):
    _serie_pos_coleta(monkeypatch, _sdk_404())
    e, loc, f = _ctx(client_loyall, "pc-x")
    v = _verb(db_session, e["id"], f["id"], loc["id"], "lugar agradável e come-se bem")
    classificar_pendentes(e["id"])
    db_session.expire_all()
    vv = db_session.get(Verbatim, v.id)
    assert vv.subpilar == "sem_lastro"
    assert vv.prompt_versao == MARCADOR_FALHA_CLASSIFICACAO
