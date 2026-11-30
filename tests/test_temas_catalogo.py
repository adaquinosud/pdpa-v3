"""Catálogo de rupturas + encaixe (fatia 1a, 28-29/11/2026): o catálogo do código bate com o
documento aprovado; o encaixe vincula só o comentário novo, aceita o texto da linha como código,
não reprocessa e não chama o modelo em simulação; a chave por empresa troca o agrupamento pelo
encaixe e a pós-coleta deixa de rodar cruzamento e ação de venda."""

from __future__ import annotations

import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from src.models.empresa import Empresa
from src.models.temas import Tema, TemaCache, VerbatimTema
from src.models.verbatim import Verbatim
from src.temas.catalogo import GENERICAS, LINHAS, linhas_para
from src.temas.encaixe import NAO_CABE, SEM_ASSUNTO, encaixar_empresa, normalizar_destino
from src.temas.rotulador import eh_sem_detalhe

DOC = Path(__file__).parent.parent / "docs" / "catalogo-de-rupturas.md"


def _linhas_do_documento():
    out, sub, lado = [], None, None
    for ln in DOC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"### (\w+) · (.+)", ln)
        if m:
            sub, lado = m.group(1), None
            continue
        if ln.startswith("## "):
            sub = None
        if ln.startswith("**Como ela quebra"):
            lado = "quebra"
        elif ln.startswith("**Como ela é cumprida"):
            lado = "cumprida"
        elif ln.startswith("**Pergunta"):
            lado = None
        elif sub and lado and ln.startswith("- "):
            out.append((sub, lado, ln[2:].strip()))
    return out


# ── o catálogo ───────────────────────────────────────────────────────────────────────────


def test_catalogo_do_codigo_bate_com_o_documento():
    assert [(s, l_, t) for _c, s, l_, t in LINHAS] == _linhas_do_documento()
    assert len(LINHAS) == 85 and sum(l_ == "quebra" for _c, _s, l_, _t in LINHAS) == 51


def test_codigo_aposentado_nao_volta():
    """30/11: Pa1-Q2 e A3-C3 saíram. Nenhum código aposentado volta ao catálogo, nem o texto
    dele, e a linha nova da espera tem código novo (não herda o histórico da antiga)."""
    from src.temas.catalogo import APOSENTADOS, TEXTO

    assert set(APOSENTADOS) == {"Pa1-Q2", "A3-C3"}
    assert not set(APOSENTADOS) & set(TEXTO)
    assert not set(APOSENTADOS.values()) & set(TEXTO.values())
    assert TEXTO["Pa1-Q7"] == "Você esperou para ser atendido mesmo estando lá."
    assert [c for c, _t in linhas_para("Pa2", "detrator")][-2:] == ["Pa2-Q5", "Pa2-Q6"]
    assert [c for c, _t in linhas_para("A3", "promotor")] == ["A3-C1", "A3-C2"]


def test_codigos_unicos_e_genericas_so_em_empatia():
    codigos = [c for c, _s, _l, _t in LINHAS]
    assert len(set(codigos)) == len(codigos)
    assert {c for c, _s, _l, t in LINHAS if t in GENERICAS} == {"Pa1-Q6", "Pa1-C3"}


def test_linhas_para_respeita_posicao_e_lado():
    assert [c for c, _t in linhas_para("Pa1", "promotor")] == ["Pa1-C1", "Pa1-C2", "Pa1-C3"]
    assert all(c.startswith("D2-Q") for c, _t in linhas_para("D2", "detrator"))
    assert linhas_para("Pa1", "conversivel") == [] and linhas_para("sem_lastro", "inativo") == []


def test_genericas_contam_como_sem_detalhe():
    assert eh_sem_detalhe("Você foi bem atendido.") and eh_sem_detalhe("Você foi mal atendido.")
    assert not eh_sem_detalhe("Alguém fez mais do que precisava fazer por você.")


def test_normalizar_destino():
    linhas = linhas_para("Pa1", "promotor")
    assert normalizar_destino("Pa1-C1", linhas) == "Pa1-C1"
    assert normalizar_destino("Você foi bem atendido", linhas) == "Pa1-C3"  # texto sem o ponto
    assert normalizar_destino("Você foi bem atendido.", linhas) == "Pa1-C3"
    assert normalizar_destino("nao_cabe", linhas) == NAO_CABE
    assert normalizar_destino("sem_assunto", linhas) == SEM_ASSUNTO
    assert normalizar_destino("D1-Q1", linhas) is None  # linha de outra posição: inválido
    assert normalizar_destino(None, linhas) is None


# ── o encaixe ────────────────────────────────────────────────────────────────────────────


def _empresa(client_loyall, db_session, sfx, catalogo=False):
    e = client_loyall.post("/api/empresas/", json={"nome": f"ECat-{sfx}"}).get_json()
    a = client_loyall.post(f"/api/empresas/{e['id']}/agrupamentos", json={"nome": "G"}).get_json()
    loc = client_loyall.post(
        f"/api/empresas/{e['id']}/locais", json={"nome": "L", "agrupamento_id": a["id"]}
    ).get_json()
    f = client_loyall.post(
        f"/api/locais/{loc['id']}/fontes", json={"conector_tipo": "google", "url": f"ChIJ_c_{sfx}"}
    ).get_json()
    if catalogo:
        db_session.get(Empresa, e["id"]).temas_catalogo = True
        db_session.commit()
    return e["id"], f["id"], loc["id"]


def _verb(db_session, eid, fid, lid, texto, sub, tipo):
    v = Verbatim(
        empresa_id=eid,
        fonte_id=fid,
        local_id=lid,
        texto=texto,
        data_criacao_original=datetime.utcnow() - timedelta(days=2),
        hash_dedup=f"h-{texto}-{datetime.utcnow().timestamp()}",
        subpilar=sub,
        tipo=tipo,
        tem_texto=True,
    )
    db_session.add(v)
    db_session.commit()
    return v.id


def _cliente(respostas):
    """Falso NA FRONTEIRA da API (o cliente, com spec): responde por id, a partir de um mapa."""
    chamadas = []

    def _create(**k):
        ids = [c["id"] for c in json.loads(k["messages"][0]["content"])]
        chamadas.append((k["system"], ids))
        out = {"r": [{"id": i, "linha": respostas.get(i, "???")} for i in ids]}
        return SimpleNamespace(
            content=[SimpleNamespace(text=json.dumps(out))],
            usage=SimpleNamespace(input_tokens=500, output_tokens=40),
        )

    cli = MagicMock(spec=["messages"])
    cli.messages = MagicMock(spec=["create"])
    cli.messages.create.side_effect = _create
    return cli, chamadas


def test_encaixe_vincula_so_o_novo_e_nao_reprocessa(client_loyall, db_session):
    eid, fid, lid = _empresa(client_loyall, db_session, "enc")
    a = _verb(db_session, eid, fid, lid, "fez questão de me levar até o carro", "Pa1", "promotor")
    b = _verb(db_session, eid, fid, lid, "ótimo atendimento da Carol", "Pa1", "promotor")
    c = _verb(db_session, eid, fid, lid, "cegonheira na porta", "D1", "detrator")
    d = _verb(db_session, eid, fid, lid, "top", "Pa1", "conversivel")
    cli, chamadas = _cliente({a: "Pa1-C1", b: "Você foi bem atendido", c: "nao_cabe"})

    m = encaixar_empresa(eid, cliente=cli)

    assert (m["encaixados"], m["genericos"], m[NAO_CABE], m["fora"], m["lotes"]) == (2, 1, 1, 1, 2)
    # cada lote viu só as linhas da própria posição e lado
    assert all("Pa1-C1 ·" in s and "D1-Q1" not in s for s, ids in chamadas if a in ids)
    db_session.expire_all()
    destino = {
        v.id: v.catalogo_destino for v in db_session.query(Verbatim).filter_by(empresa_id=eid)
    }
    assert destino == {a: "Pa1-C1", b: "Pa1-C3", c: NAO_CABE, d: "fora"}
    temas = {t.codigo: t for t in db_session.query(Tema).filter_by(empresa_id=eid)}
    assert set(temas) == {"Pa1-C1", "Pa1-C3"} and temas["Pa1-C3"].generica is True
    assert temas["Pa1-C1"].nome == "Alguém fez mais do que precisava fazer por você."
    links = db_session.query(VerbatimTema).filter_by(origem="catalogo").all()
    assert sorted(x.verbatim_id for x in links) == [a, b]

    # segunda rodada: nada pendente → nenhuma chamada, nenhum vínculo novo
    n_antes = len(chamadas)
    m2 = encaixar_empresa(eid, cliente=cli)
    assert m2["lotes"] == 0 and len(chamadas) == n_antes


def test_resposta_invalida_volta_para_a_fila(client_loyall, db_session):
    eid, fid, lid = _empresa(client_loyall, db_session, "inv")
    a = _verb(db_session, eid, fid, lid, "muito bom", "Pa1", "promotor")
    cli, _ch = _cliente({a: "D1-Q1"})  # linha de outra posição
    m = encaixar_empresa(eid, cliente=cli)
    assert m["invalidos"] == 1 and m["encaixados"] == 0
    db_session.expire_all()
    assert db_session.get(Verbatim, a).catalogo_destino is None  # tenta de novo na próxima


def test_simulacao_nao_chama_nem_grava(client_loyall, db_session):
    eid, fid, lid = _empresa(client_loyall, db_session, "dry")
    a = _verb(db_session, eid, fid, lid, "muito bom", "Pa1", "promotor")
    cli, chamadas = _cliente({a: "Pa1-C1"})
    m = encaixar_empresa(eid, cliente=cli, dry_run=True)
    assert m["comentarios"] == 1 and m["lotes"] == 1 and chamadas == []
    db_session.expire_all()
    assert db_session.get(Verbatim, a).catalogo_destino is None


def test_reclassificar_zera_destino_e_o_encaixe_troca_o_vinculo(client_loyall, db_session):
    eid, fid, lid = _empresa(client_loyall, db_session, "recl")
    a = _verb(db_session, eid, fid, lid, "fiquei uma hora esperando na loja", "D1", "detrator")
    cli, _ch = _cliente({a: "D1-Q1"})
    encaixar_empresa(eid, cliente=cli)
    db_session.expire_all()
    v = db_session.get(Verbatim, a)
    assert v.catalogo_destino == "D1-Q1"

    v.subpilar = "Pa1"  # reclassificação (quinta regra: estava na loja → Empatia)
    db_session.commit()
    assert db_session.get(Verbatim, a).catalogo_destino is None
    v.tipo = "detrator"  # mesmo valor: não zera de novo nem quebra
    db_session.commit()

    cli2, _ch2 = _cliente({a: "Pa1-Q7"})
    encaixar_empresa(eid, cliente=cli2)
    db_session.expire_all()
    links = db_session.query(VerbatimTema).filter_by(verbatim_id=a, origem="catalogo").all()
    assert [db_session.get(Tema, x.tema_id).codigo for x in links] == [
        "Pa1-Q7"
    ]  # trocou, não somou


def test_reabrir_baldes_devolve_a_posicao_inteira_e_aposenta_o_tema(client_loyall, db_session):
    """Troca de linhas (30/11): o balde inteiro volta à fila (linha, genérica, não cabe, sem
    assunto), os vínculos de catálogo saem, o tema do código aposentado fica inativo (não apaga);
    outras posições e outros tipos não mexem. Depois, o encaixe usa as linhas atuais."""
    from src.temas.encaixe import reabrir_baldes

    eid, fid, lid = _empresa(client_loyall, db_session, "reab")
    q = _verb(db_session, eid, fid, lid, "ninguém veio me atender na loja", "Pa1", "detrator")
    g = _verb(db_session, eid, fid, lid, "atendimento péssimo", "Pa1", "detrator")
    n = _verb(db_session, eid, fid, lid, "devolução demorou", "Pa2", "detrator")
    elogio = _verb(db_session, eid, fid, lid, "me trataram bem", "Pa1", "promotor")
    outra = _verb(db_session, eid, fid, lid, "ninguém atende o telefone", "D1", "detrator")
    velho = Tema(
        empresa_id=eid,
        nome="Tinha gente disponível e nenhuma delas veio até você.",
        slug="pa1-q2",
        codigo="Pa1-Q2",
        subpilar="Pa1",
        lado="quebra",
    )
    db_session.add(velho)
    db_session.commit()
    db_session.add(VerbatimTema(verbatim_id=q, tema_id=velho.id, confianca=1.0, origem="catalogo"))
    for vid, dest in (
        (q, "Pa1-Q2"),
        (g, "Pa1-Q6"),
        (n, NAO_CABE),
        (elogio, "Pa1-C3"),
        (outra, "D1-Q1"),
    ):
        db_session.get(Verbatim, vid).catalogo_destino = dest
    db_session.commit()

    r = reabrir_baldes(eid, [("Pa1", "detrator"), ("Pa2", "detrator")])

    assert r == {"reabertos": 3, "temas_inativados": 1}
    db_session.expire_all()
    destino = {
        v.id: v.catalogo_destino for v in db_session.query(Verbatim).filter_by(empresa_id=eid)
    }
    assert destino == {q: None, g: None, n: None, elogio: "Pa1-C3", outra: "D1-Q1"}
    assert db_session.get(Tema, velho.id).ativo is False
    assert db_session.get(Tema, velho.id).nome.startswith("Tinha gente")  # histórico fica
    assert db_session.query(VerbatimTema).filter_by(tema_id=velho.id).count() == 0

    cli, chamadas = _cliente({q: "Pa1-Q7", g: "Pa1-Q6", n: "Pa2-Q5"})
    m = encaixar_empresa(eid, cliente=cli)
    assert m["encaixados"] == 3
    assert all("Pa1-Q2" not in sis and "Pa1-Q7 ·" in sis for sis, ids in chamadas if q in ids)
    db_session.expire_all()
    assert db_session.get(Verbatim, n).catalogo_destino == "Pa2-Q5"
    assert db_session.get(Tema, velho.id).ativo is False  # o encaixe não reativa o aposentado


def test_comando_de_troca_simula_e_executa(client_loyall, db_session, app, monkeypatch):
    """O comando inteiro, numa thread nova (sem a requisição aberta do client_loyall): sem
    --executar não grava; com ele reabre, encaixa nas linhas atuais, grava o custo no odômetro
    e chama a pós-coleta forçada."""
    import threading

    from src.models.custo_execucao import CustoExecucao
    from src.temas.pos_coleta import ResumoPosColeta

    eid, fid, lid = _empresa(client_loyall, db_session, "cmd", catalogo=True)
    q = _verb(db_session, eid, fid, lid, "esperei na loja e ninguém veio", "Pa1", "detrator")
    db_session.get(Verbatim, q).catalogo_destino = "Pa1-Q2"
    db_session.commit()
    cli, _ch = _cliente({q: "Pa1-Q7"})
    monkeypatch.setattr("src.classifier.classifier_v3._get_client", lambda: cli)
    forcados = []

    def _pc(empresa_id, **k):
        forcados.append((empresa_id, k.get("force")))
        r = ResumoPosColeta(empresa_id=empresa_id)
        r.executou = True
        return r

    monkeypatch.setattr("src.temas.pos_coleta.executar_pos_coleta", _pc)

    def _rodar(args):
        out = {}
        t = threading.Thread(target=lambda: out.update(r=app.test_cli_runner().invoke(args=args)))
        t.start()
        t.join()
        return out["r"]

    base = ["temas-catalogo-reencaixar", "--empresa", str(eid), "--baldes", "Pa1:detrator"]
    r = _rodar(base)
    assert r.exit_code == 0, r.output
    assert "1 comentários a reabrir" in r.output and "SIMULAÇÃO" in r.output
    db_session.expire_all()
    assert db_session.get(Verbatim, q).catalogo_destino == "Pa1-Q2" and forcados == []

    r = _rodar(base + ["--executar"])
    assert r.exit_code == 0, r.output
    assert "encaixados 1" in r.output
    db_session.expire_all()
    assert db_session.get(Verbatim, q).catalogo_destino == "Pa1-Q7"
    assert forcados == [(eid, True)]
    assert (
        db_session.query(CustoExecucao).filter_by(empresa_id=eid, origem="troca_catalogo").count()
        == 1
    )


# ── a chave por empresa: pipeline e pós-coleta ───────────────────────────────────────────


def test_pipeline_com_catalogo_encaixa_e_nao_agrupa(client_loyall, db_session, monkeypatch):
    import src.temas.pipeline as P

    eid, fid, lid = _empresa(client_loyall, db_session, "pipe", catalogo=True)
    a = _verb(db_session, eid, fid, lid, "fez mais do que precisava", "Pa1", "promotor")
    cli, _ch = _cliente({a: "Pa1-C1"})
    monkeypatch.setattr("src.classifier.classifier_v3._get_client", lambda: cli)

    def _nao(*a_, **k):
        raise AssertionError("empresa no catálogo não agrupa")

    monkeypatch.setattr(P, "clusterizar_bucket", _nao)
    r = P.processar_empresa(eid)
    assert r.catalogo and r.vinculos_criados == 1 and r.encaixe_in == 500
    db_session.expire_all()
    (cache,) = db_session.query(TemaCache).filter_by(empresa_id=eid).all()
    assert cache.tema_label == "Alguém fez mais do que precisava fazer por você."


def test_pos_coleta_com_catalogo_nao_roda_cruzamento_nem_acao(
    client_loyall, db_session, monkeypatch
):
    import src.temas.pos_coleta as pc
    from src.models.custo_execucao import CustoExecucao

    eid, fid, lid = _empresa(client_loyall, db_session, "pc", catalogo=True)
    monkeypatch.setattr(
        pc, "classificar_pendentes", lambda *a, **k: {"classificados": 0, "falhas": 0}
    )
    monkeypatch.setattr(pc, "_classificar_casos_ra", lambda *a, **k: {"in": 0, "out": 0})
    monkeypatch.setattr(pc, "embed_verbatins_pendentes", lambda eid: {"gerados": 0})
    monkeypatch.setattr(
        pc,
        "processar_empresa",
        lambda eid, **k: SimpleNamespace(
            catalogo=True,
            encaixe_in=1000,
            encaixe_out=100,
            clusters_rotulados=0,
            custo_usd_acumulado=0.0015,
            falha_sistemica=False,
            falha_sistemica_motivo=None,
        ),
    )
    for nome in (
        "detectar_e_persistir_literais",
        "detectar_e_persistir_semanticos",
        "gerar_e_persistir_acoes",
    ):
        monkeypatch.setattr(
            pc, nome, lambda *a, n=nome, **k: pytest.fail(f"{n} não roda no catálogo")
        )

    r = pc.executar_pos_coleta(eid, limiar=50, force=True)
    assert r.executou and r.acoes == 0 and r.cruz_literais == 0
    (linha,) = db_session.query(CustoExecucao).filter_by(empresa_id=eid).all()
    partes = {p["componente"]: p for p in json.loads(linha.partes_json)}
    assert partes["encaixe_catalogo"]["natureza"] == "medido" and "rotulagem_temas" not in partes
