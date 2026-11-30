"""Catálogo de rupturas: as linhas fixas de cada posição, pelos dois lados (28/11/2026).

Fonte de verdade do TEXTO: ``docs/catalogo-de-rupturas.md`` (aprovado pelo Alexandre). Este módulo
é a cópia que o código lê; ``tests/test_temas_catalogo.py`` falha se os dois divergirem.

O CÓDIGO de cada linha é a identidade do tema e NUNCA muda nem é reaproveitado: linha apagada
deixa buraco na numeração; linha nova ganha código novo. Reaproveitar código faria uma linha nova
herdar o histórico de outra. Por isso os códigos estão escritos aqui, não calculados.

Lado: promotor → ``cumprida``; detrator → ``quebra``; conversível e inativo ficam fora do encaixe.
As linhas genéricas («Você foi bem atendido.» / «Você foi mal atendido.») contam como "sem
detalhe" (``rotulador.eh_sem_detalhe``): somam no volume, nunca são eleitas nem ranqueadas.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

# (código, subpilar, lado, texto) — ordem do documento
LINHAS: List[Tuple[str, str, str, str]] = [
    (
        "P1-Q1",
        "P1",
        "quebra",
        "Você descobriu depois que o que te venderam não era o que você ia receber.",
    ),
    ("P1-Q2", "P1", "quebra", "Apareceu um custo que ninguém tinha falado antes de você fechar."),
    ("P1-Q3", "P1", "quebra", "O que estava incluído quando você fechou deixou de estar."),
    ("P1-Q4", "P1", "quebra", "Você teve que provar o que tinham te prometido."),
    ("P1-C1", "P1", "cumprida", "Chegou exatamente o que tinham dito que ia chegar."),
    ("P1-C2", "P1", "cumprida", "Você não teve surpresa nenhuma depois de fechar."),
    ("P1-C3", "P1", "cumprida", "Quem te atendeu disse também o que não estava incluído."),
    ("P2-Q1", "P2", "quebra", "O que chegou não era o que tinham te mostrado."),
    (
        "P2-Q2",
        "P2",
        "quebra",
        "Você aceitou assim mesmo, sem reclamar, porque reclamar daria mais trabalho.",
    ),
    ("P2-Q3", "P2", "quebra", "Veio com algo faltando e você só percebeu depois."),
    ("P2-C1", "P2", "cumprida", "O que chegou estava do jeito que tinham mostrado."),
    ("P2-C2", "P2", "cumprida", "Ficou pronto de primeira, sem você precisar voltar."),
    ("P3-Q1", "P3", "quebra", "Dependeu de quem te atendeu."),
    ("P3-Q2", "P3", "quebra", "Foi bom uma vez e ruim na seguinte, sem você ter mudado nada."),
    ("P3-Q3", "P3", "quebra", "Cada vez que você volta, a regra é outra."),
    ("P3-Q4", "P3", "quebra", "Já tentou ser atendido por outra pessoa de lá e não foi igual."),
    ("P3-C1", "P3", "cumprida", "Foi igual às outras vezes."),
    ("P3-C2", "P3", "cumprida", "Qualquer pessoa de lá te atendeu do mesmo jeito."),
    ("P3-C3", "P3", "cumprida", "Você já sabe o que esperar quando procura eles."),
    ("D1-Q1", "D1", "quebra", "Você tentou falar com eles sem estar lá e não chegou em ninguém."),
    ("D1-Q2", "D1", "quebra", "Você tentou por mais de um caminho e nenhum funcionou."),
    ("D1-Q3", "D1", "quebra", "Você mandou mensagem e ninguém respondeu."),
    ("D1-C1", "D1", "cumprida", "Você conseguiu falar com alguém sem precisar ir até lá."),
    ("D1-C2", "D1", "cumprida", "Alguém te respondeu no mesmo dia."),
    (
        "D1-C3",
        "D1",
        "cumprida",
        "Você conseguiu o que precisava pelo caminho mais fácil para você.",
    ),
    ("D2-Q1", "D2", "quebra", "O seu problema foi respondido, mas não foi resolvido."),
    ("D2-Q2", "D2", "quebra", "Você contou a mesma história para três pessoas diferentes."),
    (
        "D2-Q3",
        "D2",
        "quebra",
        "Você foi mandado de um lugar para outro com o seu problema e ninguém assumiu.",
    ),
    ("D2-Q4", "D2", "quebra", "Voltou a acontecer depois de te dizerem que estava resolvido."),
    ("D2-Q5", "D2", "quebra", "Levaram mais tempo do que tinham dito."),
    ("D2-Q6", "D2", "quebra", "Ninguém te deu notícia enquanto o seu problema estava com eles."),
    ("D2-C1", "D2", "cumprida", "Deu errado e alguém resolveu sem você precisar insistir."),
    ("D2-C2", "D2", "cumprida", "A primeira pessoa que te atendeu resolveu."),
    ("D2-C3", "D2", "cumprida", "Resolveram e te avisaram que estava resolvido."),
    ("D2-C4", "D2", "cumprida", "Entregaram antes do prazo que tinham dado."),
    ("D3-Q1", "D3", "quebra", "Você descobriu sozinho que algo tinha mudado."),
    ("D3-Q2", "D3", "quebra", "Você soube pelo problema, não pelo aviso."),
    ("D3-Q3", "D3", "quebra", "Avisaram depois que já não dava para fazer nada."),
    ("D3-Q4", "D3", "quebra", "Você perguntou, e só então te contaram."),
    ("D3-C1", "D3", "cumprida", "Te avisaram antes de você perceber."),
    (
        "D3-C2",
        "D3",
        "cumprida",
        "Te procuraram para falar de algo que você ainda não tinha notado.",
    ),
    ("D3-C3", "D3", "cumprida", "Avisaram em tempo de você decidir."),
    ("Pa1-Q1", "Pa1", "quebra", "Você foi medido pela sua aparência antes de ser atendido."),
    ("Pa1-Q7", "Pa1", "quebra", "Você esperou para ser atendido mesmo estando lá."),
    ("Pa1-Q3", "Pa1", "quebra", "Você teve a sensação de pedir um favor por algo que ia pagar."),
    (
        "Pa1-Q4",
        "Pa1",
        "quebra",
        "O interesse por você mudou quando ficou claro quanto você ia gastar.",
    ),
    (
        "Pa1-Q5",
        "Pa1",
        "quebra",
        "Você foi mandado para outra pessoa em vez de ser atendido por quem estava na sua frente.",
    ),
    ("Pa1-Q6", "Pa1", "quebra", "Você foi mal atendido."),
    ("Pa1-C1", "Pa1", "cumprida", "Alguém fez mais do que precisava fazer por você."),
    ("Pa1-C2", "Pa1", "cumprida", "Você foi tratado como pessoa, não como mais um da fila."),
    ("Pa1-C3", "Pa1", "cumprida", "Você foi bem atendido."),
    ("Pa2-Q1", "Pa2", "quebra", "Você deixou de pedir algo, por achar que a resposta seria não."),
    ("Pa2-Q2", "Pa2", "quebra", "Toda flexibilidade vem de um lado só, e é sempre o seu."),
    (
        "Pa2-Q3",
        "Pa2",
        "quebra",
        "Quando você precisou de uma folga, virou exceção difícil. Quando eles precisaram, virou compreensão.",  # noqa: E501
    ),
    ("Pa2-Q4", "Pa2", "quebra", "O que eles economizaram com você nunca chegou até você."),
    ("Pa2-Q5", "Pa2", "quebra", "O dinheiro que eles tinham que te devolver demorou a chegar."),
    (
        "Pa2-Q6",
        "Pa2",
        "quebra",
        "Você entregou uma coisa sua e ela voltou pior do que estava.",
    ),
    (
        "Pa2-C1",
        "Pa2",
        "cumprida",
        "Você pediu uma exceção e conseguiu, sem que isso te custasse depois.",
    ),
    ("Pa2-C2", "Pa2", "cumprida", "Eles cederam em algo sem você ter que negociar."),
    ("Pa2-C3", "Pa2", "cumprida", "O que eles economizaram com você chegou até você."),
    ("Pa3-Q1", "Pa3", "quebra", "Depois de fechar, quem te atendia desapareceu."),
    ("Pa3-Q2", "Pa3", "quebra", "Você teve que explicar tudo de novo, do começo."),
    ("Pa3-Q3", "Pa3", "quebra", "Eles só te procuram quando é para vender outra coisa."),
    ("Pa3-Q4", "Pa3", "quebra", "Você virou um número depois que o negócio foi feito."),
    ("Pa3-C1", "Pa3", "cumprida", "Quando você voltou, sabiam quem você era."),
    ("Pa3-C2", "Pa3", "cumprida", "A mesma pessoa continuou te atendendo depois da venda."),
    ("Pa3-C3", "Pa3", "cumprida", "Te procuraram sem ser para vender nada."),
    ("A1-Q1", "A1", "quebra", "Você hesitou quando te perguntaram por que escolheu eles."),
    ("A1-Q2", "A1", "quebra", "Você deixou de recomendar para não se comprometer."),
    ("A1-Q3", "A1", "quebra", "Você se arrependeu da escolha e não contou para ninguém."),
    ("A1-C1", "A1", "cumprida", "Você recomendou para alguém sem ninguém pedir."),
    ("A1-C2", "A1", "cumprida", "Você responderia na hora por que continua com eles."),
    ("A1-C3", "A1", "cumprida", "Você defendeu a escolha quando alguém questionou."),
    ("A2-Q1", "A2", "quebra", "Você sabia mais do assunto que quem te atendeu."),
    ("A2-Q2", "A2", "quebra", "Você teve que pesquisar sozinho o que eles deviam ter explicado."),
    (
        "A2-Q3",
        "A2",
        "quebra",
        "Te responderam com o que estava no papel, não com o que você precisava saber.",
    ),
    ("A2-Q4", "A2", "quebra", "Te explicaram só depois que deu errado."),
    ("A2-C1", "A2", "cumprida", "Te explicaram algo que você ainda não sabia."),
    ("A2-C2", "A2", "cumprida", "Alguém te ensinou sem você ter perguntado."),
    (
        "A3-Q1",
        "A3",
        "quebra",
        "Você pediu algo que não ia resolver, e eles venderam de qualquer jeito.",
    ),
    ("A3-Q2", "A3", "quebra", "Ninguém te disse que havia um caminho melhor."),
    ("A3-Q3", "A3", "quebra", "Você só soube da opção melhor depois de ter escolhido."),
    ("A3-Q4", "A3", "quebra", "Eles te ofereceram o que era melhor para eles."),
    ("A3-C1", "A3", "cumprida", "Te disseram que o que você pediu não ia resolver."),
    ("A3-C2", "A3", "cumprida", "Te indicaram um caminho mais barato do que o que você ia levar."),
]

# Códigos que saíram do catálogo. Não voltam e não são reaproveitados (o tema deles fica inativo,
# com o nome antigo, para o histórico). 30/11/2026: Pa1-Q2 trocada pela Pa1-Q7 (espera estando
# lá, linha mais larga: troca e não soma); A3-C3 repetia a A3-C1.
APOSENTADOS: Dict[str, str] = {
    "Pa1-Q2": "Tinha gente disponível e nenhuma delas veio até você.",
    "A3-C3": "Te disseram para não fazer algo que você estava decidido a fazer.",
}

GENERICAS = frozenset({"Você foi bem atendido.", "Você foi mal atendido."})
LADO_DO_TIPO = {"promotor": "cumprida", "detrator": "quebra"}

TEXTO: Dict[str, str] = {c: t for c, _s, _l, t in LINHAS}


def linhas_para(subpilar: Optional[str], tipo: Optional[str]) -> List[Tuple[str, str]]:
    """``[(código, texto)]`` que o encaixe oferece a um comentário: só a posição e o lado que o
    classificador deu. Vazio para conversível/inativo, sem_lastro ou posição desconhecida."""
    lado = LADO_DO_TIPO.get(tipo or "")
    return [(c, t) for c, s, l_, t in LINHAS if s == subpilar and l_ == lado]


def eh_generica(texto: Optional[str]) -> bool:
    return (texto or "").strip() in GENERICAS
