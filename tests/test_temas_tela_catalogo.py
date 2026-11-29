"""Fatia 1c (29/11/2026): com o catálogo ligado, a aba Temas mostra todas as linhas dos dois lados,
inclusive as zeradas, com genérica, sem assunto, não cabe e pendente no rodapé de cada lado; o
impresso fica com as listas que já tinha e ganha a linha da genérica no pé."""

from __future__ import annotations

from datetime import datetime, timedelta

from flask import render_template

from src.models.empresa import Empresa
from src.models.temas import Tema
from src.models.verbatim import Verbatim
from src.temas.catalogo import TEXTO
from src.temas.tela_catalogo import generica_do_impresso, montar_tela

# Pa1, crítica: 2 na linha Pa1-Q2, 1 na genérica, 1 sem assunto, 1 não cabe, 1 ainda sem encaixe.
# Pa1, elogio: 1 na linha Pa1-C2, 1 na genérica.
DESTINOS = [
    ("detrator", "Pa1-Q2"),
    ("detrator", "Pa1-Q2"),
    ("detrator", "Pa1-Q6"),
    ("detrator", "sem_assunto"),
    ("detrator", "nao_cabe"),
    ("detrator", None),
    ("promotor", "Pa1-C2"),
    ("promotor", "Pa1-C3"),
]


def _empresa(client_loyall, db_session, sfx, catalogo=True):
    e = client_loyall.post("/api/empresas/", json={"nome": f"ETela-{sfx}"}).get_json()
    a = client_loyall.post(f"/api/empresas/{e['id']}/agrupamentos", json={"nome": "G"}).get_json()
    loc = client_loyall.post(
        f"/api/empresas/{e['id']}/locais", json={"nome": "L", "agrupamento_id": a["id"]}
    ).get_json()
    f = client_loyall.post(
        f"/api/locais/{loc['id']}/fontes",
        json={"conector_tipo": "google", "url": f"ChIJ_tela_{sfx}"},
    ).get_json()
    eid = e["id"]
    for i, (tipo, destino) in enumerate(DESTINOS):
        v = Verbatim(
            empresa_id=eid,
            fonte_id=f["id"],
            local_id=loc["id"],
            texto=f"comentário {i} {destino}",
            data_criacao_original=datetime.utcnow() - timedelta(days=3),
            hash_dedup=f"tela-{sfx}-{i}",
            subpilar="Pa1",
            tipo=tipo,
            tem_texto=True,
        )
        db_session.add(v)
        db_session.flush()
        v.catalogo_destino = destino
    db_session.add(
        Tema(
            empresa_id=eid,
            nome=TEXTO["Pa1-Q2"],
            slug="pa1-q2",
            codigo="Pa1-Q2",
            subpilar="Pa1",
            lado="quebra",
        )
    )
    db_session.get(Empresa, eid).temas_catalogo = catalogo
    db_session.commit()
    return eid


def _lado(tela, sub, tipo):
    pos = next(p for p in tela["posicoes"] if p["subpilar"] == sub)
    return next(ld for ld in pos["lados"] if ld["tipo"] == tipo)


def test_montar_tela_conta_as_linhas_os_zeros_e_o_rodape(client_loyall, db_session):
    eid = _empresa(client_loyall, db_session, "num")
    tela = montar_tela(db_session, eid)

    assert tela["linhas_total"] == 84 - 2  # as duas genéricas vão para o rodapé
    assert tela["linhas_com_comentario"] == 2
    crit = _lado(tela, "Pa1", "detrator")
    assert crit["rodape"]["base"] == 6
    assert crit["linhas"][0]["codigo"] == "Pa1-Q2"
    assert (crit["linhas"][0]["n"], crit["linhas"][0]["pct"]) == (2, 33)
    assert crit["linhas"][0]["tema_id"] is not None
    assert all(x["n"] == 0 for x in crit["linhas"][1:])  # zeradas aparecem, no fim
    assert "Pa1-Q6" not in {x["codigo"] for x in crit["linhas"]}
    r = crit["rodape"]
    assert (r["generica"]["n"], r["generica"]["pct"]) == (1, 17)
    assert r["sem_assunto"]["n"] == r["nao_cabe"]["n"] == r["pendente"]["n"] == 1
    assert crit["generica_texto"] == TEXTO["Pa1-Q6"]
    p1 = _lado(tela, "P1", "detrator")  # posição sem comentário: linhas zeradas, sem genérica
    assert p1["rodape"]["base"] == 0 and p1["linhas"] and p1["generica_texto"] is None


def test_aba_temas_com_catalogo_mostra_tudo(client_loyall, db_session):
    eid = _empresa(client_loyall, db_session, "aba")
    html = client_loyall.get(f"/empresas/{eid}/explorar/tab/temas").get_data(as_text=True)

    assert "Assuntos por posição" in html and "Top temas por subpilar" not in html
    assert TEXTO["Pa1-Q2"] in html and TEXTO["Pa1-Q1"] in html  # com comentário e zerada
    assert f"Linha geral («{TEXTO['Pa1-Q6']}»): <strong>1</strong> (17%)" in html
    assert "aguardando encaixe: <strong>1</strong>" in html
    assert "ações N5" not in html and "Temas transversais" not in html


def test_aba_temas_sem_catalogo_fica_como_era(client_loyall, db_session):
    eid = _empresa(client_loyall, db_session, "off", catalogo=False)
    html = client_loyall.get(f"/empresas/{eid}/explorar/tab/temas").get_data(as_text=True)
    assert "Top temas por subpilar" in html and "Assuntos por posição" not in html


def test_impresso_genérica_no_pé(client_loyall, db_session):
    eid = _empresa(client_loyall, db_session, "imp")
    g = generica_do_impresso(db_session, db_session.get(Empresa, eid))
    assert g["detrator"] == {"n": 1, "base": 6, "pct": 17, "texto": TEXTO["Pa1-Q6"]}
    assert (g["promotor"]["n"], g["promotor"]["base"]) == (1, 2)

    html = render_template("relatorios/_rodape_generica.html", g=g["detrator"], onde="lista")
    assert TEXTO["Pa1-Q6"].endswith(".")
    assert (
        f"Na linha geral: 1 de 6 (17%) ficaram em “{TEXTO['Pa1-Q6'][:-1]}”. Contam na base" in html
    )
    assert "não entram na lista" in html
    vazio = {"n": 0, "base": 6, "pct": 0, "texto": "x"}
    assert render_template("relatorios/_rodape_generica.html", g=vazio, onde="lista").strip() == ""

    db_session.get(Empresa, eid).temas_catalogo = False
    db_session.commit()
    assert generica_do_impresso(db_session, db_session.get(Empresa, eid)) is None


def test_impressos_incluem_o_rodape():
    """Os dois impressos chamam o mesmo rodapé, com a chave que o montar_dados entrega."""
    from pathlib import Path

    raiz = Path(__file__).resolve().parents[1] / "templates" / "relatorios"
    parecer = (raiz / "parecer.html").read_text(encoding="utf-8")
    pontual = (raiz / "diagnostico_pontual.html").read_text(encoding="utf-8")
    assert parecer.count('include "relatorios/_rodape_generica.html"') == 2
    assert "d.ato2_generica" in parecer
    assert 'include "relatorios/_rodape_generica.html"' in pontual
    assert "d.temas_generica" in pontual


def test_subtitulo_07_no_catalogo_sem_vocabulario_interno():
    """O subtítulo da seção 07 com o catálogo ligado vai ao cliente: sem "inteligência
    artificial" e sem "catálogo de rupturas", que é nome nosso (29/11)."""
    from pathlib import Path

    raiz = Path(__file__).resolve().parents[1] / "templates" / "relatorios"
    pontual = (raiz / "diagnostico_pontual.html").read_text(encoding="utf-8")
    ramo = pontual.split("{% if d.temas_generica %}", 1)[1].split("{% else %}", 1)[0]
    texto = " ".join(ramo.split())
    assert "lista fixa de assuntos, a mesma para qualquer empresa" in texto
    assert "inteligência artificial" not in texto.lower()
    assert "catálogo de rupturas" not in texto.lower()

    sem_catalogo = pontual.split("{% if d.temas_generica %}", 1)[1].split("{% else %}", 1)[1]
    sem_catalogo = " ".join(sem_catalogo.split("{% endif %}", 1)[0].split())
    assert "Padrões recorrentes nos comentários coletados, agrupados por tipo." in sem_catalogo
    assert "inteligência artificial" not in sem_catalogo.lower()


def test_nome_de_tema_nao_e_cortado():
    """Com o catálogo, o nome do tema é a frase inteira da linha: onde ele aparece, quebra linha
    em vez de cortar com reticências (29/11)."""
    from pathlib import Path

    raiz = Path(__file__).resolve().parents[1] / "templates" / "partials"
    alvos = {
        "painel_temas_modal.html": "{{ t.nome }}",
        "painel_quarter_detalhe.html": "{{ d.tema.nome }}",
        "explorar_temas.html": "{{ tm.label }}",
    }
    for arq, expr in alvos.items():
        linhas = [ln for ln in (raiz / arq).read_text(encoding="utf-8").splitlines() if expr in ln]
        assert linhas, arq
        for ln in linhas:
            assert "truncate" not in ln, f"{arq}: {ln.strip()}"
