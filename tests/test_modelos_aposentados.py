"""Nenhum nome de modelo aposentado pela Anthropic escrito no código.

Origem (05/12/2026): o claude-sonnet-4-5-20250929 foi aposentado em 30/11/2026 e o resgate e a
escalada do classificador passaram a receber 404 em silêncio — o nome sobrevivia em defaults de
``getattr`` espalhados. Este teste varre o texto dos arquivos (não importa nada), então pega o
nome em constante, default, comentário de config e ``.env.example``.

A lista vem da página oficial, lida em 05/12/2026:
https://platform.claude.com/docs/en/about-claude/model-deprecations (tabela "Model status" com
estado Retired + seção "Deprecation history"). A página não tem data de atualização: quando a
Anthropic aposentar outro modelo, ACRESCENTE aqui (o teste só sabe o que a lista sabe).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

APOSENTADOS = {
    # tabela "Model status", estado Retired
    "claude-opus-4-1-20250805",
    "claude-opus-4-20250514",
    "claude-sonnet-4-5-20250929",
    "claude-sonnet-4-20250514",
    "claude-3-7-sonnet-20250219",
    "claude-3-5-haiku-20241022",
    "claude-3-haiku-20240307",
    # seção "Deprecation history"
    "claude-3-opus-20240229",
    "claude-3-5-sonnet-20240620",
    "claude-3-5-sonnet-20241022",
    "claude-3-sonnet-20240229",
    "claude-2.0",
    "claude-2.1",
    "claude-1.0",
    "claude-1.1",
    "claude-1.2",
    "claude-1.3",
    "claude-instant-1.0",
    "claude-instant-1.1",
    "claude-instant-1.2",
}

# Exceção DECLARADA, uma linha por arquivo, com o motivo. Parte B (não autorizada em 05/12): a
# leitura editorial do painel chama o 4.5 de propósito-por-omissão — trocar o nome a religaria,
# paga a cada abertura do Explorar e sem cache. Quando a Parte B for decidida, a linha SAI daqui
# (o teste ``test_excecao_ainda_e_necessaria`` falha se ela sobrar sem motivo).
EXCECOES = {
    "src/api/painel_leitura.py": "claude-sonnet-4-5-20250929",
}

ARQUIVOS = [
    *sorted((RAIZ / "src").rglob("*.py")),
    *sorted((RAIZ / "src").rglob("*.html")),
    RAIZ / "app.py",
    RAIZ / "render.yaml",
    RAIZ / ".env.example",
]

PADRAO = re.compile(r"claude-[a-z0-9][a-z0-9.\-]*[a-z0-9]")


def _ocorrencias() -> list[tuple[str, int, str]]:
    achados = []
    for arq in ARQUIVOS:
        if not arq.exists():
            continue
        rel = arq.relative_to(RAIZ).as_posix()
        for n, linha in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
            for nome in PADRAO.findall(linha):
                if nome in APOSENTADOS:
                    achados.append((rel, n, nome))
    return achados


def test_nenhum_modelo_aposentado_no_codigo():
    ruins = [(a, n, m) for a, n, m in _ocorrencias() if EXCECOES.get(a) != m]
    assert not ruins, "modelo aposentado escrito no código:\n" + "\n".join(
        f"  {a}:{n} {m}" for a, n, m in ruins
    )


def test_excecao_ainda_e_necessaria():
    vistos = {(a, m) for a, _n, m in _ocorrencias()}
    sobrando = [(a, m) for a, m in EXCECOES.items() if (a, m) not in vistos]
    assert not sobrando, f"exceção sem uso, remova de EXCECOES: {sobrando}"


def test_o_teste_pega_um_nome_aposentado(tmp_path, monkeypatch):
    """O teste do teste (CLAUDE.md §7): um arquivo com o nome aposentado TEM de ser pego."""
    falso = tmp_path / "x.py"
    falso.write_text('MODELO = "claude-sonnet-4-5-20250929"\n', encoding="utf-8")
    monkeypatch.setattr(sys.modules[__name__], "RAIZ", tmp_path)
    monkeypatch.setattr(sys.modules[__name__], "ARQUIVOS", [falso])
    assert _ocorrencias() == [("x.py", 1, "claude-sonnet-4-5-20250929")]


def test_default_do_classificador_e_ativo():
    from src.config import Config

    assert Config.CLASSIFIER_SONNET_MODEL not in APOSENTADOS
