"""Classificador PDPA v3.0 com escalada Haiku→Sonnet.

Refatorado de ``pdpa-v2/classifier.py``. Adaptações principais:

- System prompt em ``src/classifier/prompts/classifier_v3_prompt.md``
  incorpora as 4 cirurgias do Bloco 3 + regra transversal promotor vs
  conversivel + resolução de ambiguidade entre subpilares vizinhos.
- Envia o ``system`` em DOIS blocos ``cache_control: ephemeral``
  (``_build_system_blocks``): (1) o prompt do classificador, estático e
  global; (2) o material de referência — dicionário vivo
  (``src/classifier/dicionarios``) + casos-limite
  (``src/classifier/casos_limite.yaml``) — estático por setor. Como o
  cache é prefix-match, o material estável fica no system, ANTES do user.
  TTL ~5 min, ~10% do custo de input após o 1º hit.
- **CP-cache (perf/cache-dicionario):** o dicionário + casos-limite eram
  injetados no *user prompt*, onde — por virem depois dos hints voláteis —
  nunca cacheavam e pagavam preço cheio (~1.800 tok) em CADA chamada.
  Movidos para o bloco 2 do system: conteúdo **byte-idêntico**, só
  reposicionado para um prefixo cacheável. Mesma decisão por verbatim.
- Retry 5x exponencial (2, 4, 8, 16, 32s) para ``RateLimitError`` e
  ``APIStatusError`` 5xx. 4xx não-429 levanta direto sem retry.
- Trunca o texto enviado à API em 4000 chars (defesa técnica — a
  persistência do verbatim continua íntegra; ver ``src/coletor/pipeline.py``).
- User prompt embute ``Empresa:``, ``Setor:`` e ``Fonte:`` como prior
  contextual quando disponíveis, mais o contexto do Local e o verbatim.
- Restrição rígida: ``subpilar = sem_lastro`` exige ``tipo = inativo``
  e vice-versa.
- ``confianca`` clamp em [0.0, 1.0]; ``subpilar`` e ``tipo`` validados
  contra conjuntos fixos.

**Escalada Haiku→Sonnet (Frente 3 do Bloco 3.1)** — 3 guard-rails:

1. **Threshold de confiança** (default ``0.6``, via env
   ``CLASSIFIER_ESCALATION_THRESHOLD``). Se a resposta de Haiku vier
   com ``confianca < threshold``, considera escalar.
2. **Orçamento mensal** (default ``$50/mês``, via env
   ``CLASSIFIER_MONTHLY_BUDGET_USD``). Antes de escalar, soma o
   ``custo_usd`` das chamadas Sonnet do mês corrente em
   ``classifier_metrics``. Se já ultrapassou o teto, **não escala** e
   marca a métrica com ``motivo_escalada = "budget_exceeded"``.
3. **Métricas persistidas** em ``classifier_metrics`` (migration 010)
   permitem auditoria post-hoc: taxa de escalada, custo agregado,
   latência por modelo, hash do texto para dedup.

**Fallback de parse Haiku→Sonnet** — além da escalada-por-confiança acima,
quando o loop de parse/validação do Haiku esgota ``HAIKU_PARSE_RETRIES`` com
``ValueError`` (modo sistemático, ex.: o Haiku põe um TIPO no campo
``subpilar``, que rerolar não corrige), ``_fallback_parse_sonnet`` escala pro
Sonnet UMA vez, sob os MESMOS guard-rails (kill-switch + teto de custo). As
duas causas de falha terminal são distinguíveis em log e em
``classifier_metrics``: ``parse_fallback_budget_estourado`` (teto estourado,
não escalou) e ``parse_fallback_sonnet_invalido`` (Sonnet também inválido).

Kill switch global: ``CLASSIFIER_ESCALATION_ENABLED=false`` desliga a
escalada inteiramente (fica só Haiku) — inclusive o fallback de parse.

Versão do prompt: v3.0.
"""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Optional

import anthropic
from anthropic import Anthropic

from src.config import get_config
import logging

logger = logging.getLogger(__name__)


# ── Constantes ───────────────────────────────────────────────────────────

PROMPT_PATH = Path(__file__).parent / "prompts" / "classifier_v3_prompt.md"
PROMPT_VERSAO = "v3.4"  # 28/11: nome decide o tipo; prazo é D2; estar no lugar é Pa1

HAIKU_MODEL = "claude-haiku-4-5-20251001"
MODEL = HAIKU_MODEL  # alias mantido para compatibilidade com imports antigos

MAX_TOKENS = 2048  # 1024 truncava JSON quando justificativa_curta era longa (B5 CP-0)
MAX_TEXTO_CHARS = 4000  # defesa técnica para a chamada API; persistência fica íntegra

MAX_RETRIES = 5
BASE_DELAY_SECONDS = 2  # backoff exponencial: 2, 4, 8, 16, 32 segundos
# Reroll em falha de parse/validação: o Haiku é não-determinístico em verbatins
# vagos (às vezes põe um tipo no campo subpilar, ou quebra o JSON). Uma nova
# tentativa costuma corrigir — diferente de 429/5xx (tratados em _call_claude).
HAIKU_PARSE_RETRIES = 3

# Preços USD por milhão de tokens — referência jan 2026.
# Revisar mensalmente em https://www.anthropic.com/pricing
PRICING_USD_PER_MTOK = {
    HAIKU_MODEL: {
        "input": 1.00,
        "output": 5.00,
        "cache_creation": 1.25,
        "cache_read": 0.10,
    },
    "claude-sonnet-4-6": {
        "input": 3.00,
        "output": 15.00,
        "cache_creation": 3.75,
        "cache_read": 0.30,
    },
}

SUBPILARES_VALIDOS = frozenset(
    {
        "P1",
        "P2",
        "P3",
        "D1",
        "D2",
        "D3",
        "Pa1",
        "Pa2",
        "Pa3",
        "A1",
        "A2",
        "A3",
        "sem_lastro",
    }
)
TIPOS_VALIDOS = frozenset({"promotor", "conversivel", "detrator", "inativo"})


# ── Dataclass de saída ───────────────────────────────────────────────────


@dataclass
class ResultadoClassificacao:
    """Resultado de uma classificação validada."""

    subpilar: str
    tipo: str
    confianca: float
    justificativa: str
    prompt_versao: str = PROMPT_VERSAO
    modelo: str = HAIKU_MODEL
    escalado: bool = False
    # Frente Jornada: etapa DOMINANTE + a confiança PRÓPRIA dela. Só preenchidos quando
    # a chamada passou a jornada da empresa (``etapas`` em ``classificar``); NULL caso
    # contrário. Extraídos de forma LENIENT (nunca falham a classificação de subpilar); a
    # validação contra a jornada da empresa fica na camada de escrita (pós-coleta).
    etapa: Optional[str] = None
    etapa_confianca: Optional[float] = None
    # Escalada por confiança que FALHOU (nome da exceção): a resposta é a do Haiku, abaixo do
    # limiar. ``None`` = não houve falha. Não vai ao banco (sem coluna); o registro é o log ERROR.
    escalada_falhou: Optional[str] = None
    # Custo em USD da classificação (Haiku + escalada Sonnet), com o preço do cache, como já
    # calculado para ``classifier_metrics``. Quem paga em série (ex.: a virada do catálogo)
    # soma isto para a trava de gasto. Não inclui rerolls de parse que falharam.
    custo_usd: float = 0.0


def modelo_sonnet() -> str:
    """Nome do modelo da segunda opinião (resgate de parse e escalada por confiança).

    Única leitura de ``CLASSIFIER_SONNET_MODEL``: sem default aqui nem nos chamadores, para que
    um nome aposentado não sobreviva escondido num ``getattr(..., default)`` (foi o que manteve o
    Sonnet 4.5 vivo depois da aposentadoria em 30/11/2026). O default mora só em ``src/config.py``.
    """
    return get_config().CLASSIFIER_SONNET_MODEL


# ── Singletons em memória ────────────────────────────────────────────────

_prompt_template: Optional[str] = None
_anthropic_client: Optional[Anthropic] = None


def _carregar_prompt() -> str:
    """Lê o system prompt do disco uma vez e cacheia em memória."""
    global _prompt_template
    if _prompt_template is None:
        _prompt_template = PROMPT_PATH.read_text(encoding="utf-8")
    return _prompt_template


def _get_client() -> Anthropic:
    """Retorna o client Anthropic (singleton no módulo)."""
    global _anthropic_client
    if _anthropic_client is None:
        config = get_config()
        if not config.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY não configurada (.env).")
        _anthropic_client = Anthropic(api_key=config.ANTHROPIC_API_KEY)
    return _anthropic_client


# ── Construção do user prompt ────────────────────────────────────────────


@lru_cache(maxsize=16)
def _build_referencia(empresa_setor: Optional[str] = None) -> str:
    """Monta o material de referência: dicionário vivo + casos-limite.

    **CP-cache (perf/cache-dicionario):** este conteúdo era injetado no
    *user prompt* (ver histórico desta função em ``_build_user_prompt``),
    onde — por vir DEPOIS dos hints voláteis — nunca entrava num prefixo
    cacheável e pagava preço cheio (~1.800 tok) em CADA chamada. Movido
    para um bloco de *system* cacheado (``_build_system_blocks``): o
    conteúdo é **byte-idêntico**, apenas reposicionado para um prefixo
    estável. Material de referência/heurística pertence ao system.

    É estável por setor (o dicionário mergeia ``base.yaml`` + setor; os
    casos-limite são globais) → ``lru_cache`` por ``empresa_setor`` hoista
    a formatação (loops + join de ~1.800 tok) para 1× por setor, em vez de
    re-rodar em cada ``classificar()``. Função pura de 1 arg hashable e
    retorno imutável (str) → cache não vaza entre setores (cada setor é uma
    chave distinta; ``None`` = só base). Espelha o ``lru_cache`` dos
    loaders ``carregar_dicionario``/``carregar_casos_limite``.

    Args:
        empresa_setor: Setor de negócio (dicionário setorial). ``None`` → só base.

    Returns:
        Texto plain (dicionário + casos-limite, com os mesmos cabeçalhos
        que antes iam no user prompt). String vazia se não houver conteúdo.
    """
    # Imports locais: evita ciclo + lru_cache resolve rapidamente após 1º hit.
    from src.classifier.casos_limite import (
        carregar_casos_limite,
        formatar_casos_limite_para_prompt,
    )
    from src.classifier.dicionarios import (
        carregar_dicionario,
        formatar_dicionario_para_prompt,
    )

    linhas: list[str] = []

    # Dicionário como heurística contextual (cabeçalho idêntico ao anterior).
    dicionario = carregar_dicionario(empresa_setor)
    if dicionario:
        linhas.append(
            "Sinais de referência (heurística — texto pode encaixar mesmo " "sem essas expressões):"
        )
        linhas.append(formatar_dicionario_para_prompt(dicionario))

    # Casos-limite (padrões de fronteira da auditoria) — cabeçalho idêntico.
    casos = carregar_casos_limite()
    if casos:
        if linhas:
            linhas.append("")
        linhas.append(
            "Padrões de fronteira (casos onde o subpilar correto NÃO é o "
            "aparente — consulte ANTES de cravar):"
        )
        linhas.append(formatar_casos_limite_para_prompt(casos))

    return "\n".join(linhas)


def _build_user_prompt(
    texto: str,
    empresa_nome: Optional[str] = None,
    empresa_setor: Optional[str] = None,
    fonte_tipo: Optional[str] = None,
    local_nome: Optional[str] = None,
    local_tipo: Optional[str] = None,
    etapas: Optional[list] = None,
) -> str:
    """Monta a mensagem do user: hints contextuais + contexto do local + verbatim.

    **CP-cache:** o dicionário vivo e os casos-limite (estáticos por setor)
    foram movidos daqui para um bloco de *system* cacheado
    (``_build_referencia`` / ``_build_system_blocks``). Aqui fica só o que
    é **volátil por chamada** — hints (empresa/setor/fonte), o contexto do
    local e o próprio verbatim — que naturalmente não cacheia.

    Args:
        texto: Verbatim já truncado em ``MAX_TEXTO_CHARS``.
        empresa_nome: Nome da empresa (opcional, prior contextual).
        empresa_setor: Setor de negócio (opcional, prior contextual).
        fonte_tipo: Tipo do conector (opcional, prior contextual).

    Returns:
        String pronta para ser enviada como mensagem do role ``user``.
    """
    linhas = []
    if empresa_nome:
        linhas.append(f"Empresa: {empresa_nome}")
    if empresa_setor:
        linhas.append(f"Setor: {empresa_setor}")
    if fonte_tipo:
        linhas.append(f"Fonte: {fonte_tipo}")

    # Contexto do LOCAL (CP local-no-prompt): sem isto, em empresa multi-tenant
    # (aeroporto) o LLM rejeitava reviews de lojas-tenant como sem_lastro ("refere-se
    # a [loja], não ao aeroporto"). A linha abaixo diz que o local É parte da empresa.
    # SALVAGUARDA anti-inversão: local válido NÃO obriga ancoragem — texto genuinamente
    # alheio (ex.: assunto técnico de voo) segue sem_lastro.
    if local_nome:
        _emp = empresa_nome or "a empresa"
        _suf = f" ({local_tipo})" if local_tipo else ""
        linhas.append(f"Local: {local_nome}{_suf} — uma loja/operação DENTRO de {_emp}.")
        linhas.append(
            "Reviews de lojas/operações dentro da empresa (locadoras, restaurantes, "
            "cafés, hotéis, lojas) SÃO parte dela: classifique a experiência do cliente "
            "COM este local nos pilares (preço→Precisão, atendimento→Parceria, "
            "rapidez/acesso→Disponibilidade, orientação→Aconselhamento). NÃO marque "
            "sem_lastro só por 'não ser o aeroporto/empresa-mãe'. Porém, se o texto for "
            "genuinamente alheio à experiência neste local (ex.: comentário técnico "
            "sobre voo sem relação com a loja), mantenha sem_lastro — o local válido "
            "NÃO obriga ancoragem."
        )

    # Frente Jornada: quando a empresa tem jornada configurada, a lista de etapas é
    # injetada AQUI (volátil, por-empresa — não no system cacheado nem com CheckConstraint
    # global, ao contrário do subpilar). Pede a etapa DOMINANTE + a confiança própria dela.
    # "nenhuma" é resposta VÁLIDA e obrigatória — verbatim que não fala de etapa não é
    # forçado numa. Tarefa FECHADA (escolher de N), validada a 90% no teste de precisão.
    if etapas:
        _lista = " · ".join(str(e) for e in etapas)
        linhas.append(
            "\nEtapas da jornada do cliente desta empresa (a EXPERIÊNCIA, não o processo "
            f"interno): {_lista}. Diga a ÚNICA etapa DOMINANTE de que o verbatim fala. Se "
            'não fala de nenhuma etapa (elogio/xingamento genérico), use "nenhuma" — NÃO '
            'force. ALÉM dos campos acima, inclua no JSON: "etapa" (uma das etapas exatas '
            'ou "nenhuma") e "etapa_confianca" (0.0-1.0).'
        )

    if linhas:
        linhas.append("")
    linhas.append(f"Verbatim: {texto}")
    return "\n".join(linhas)


# ── Métricas: orçamento + persistência ────────────────────────────────────


def _get_db_path() -> Optional[str]:
    """Retorna o path do arquivo SQLite (ou None se não-SQLite/in-memory)."""
    try:
        config = get_config()
        uri = config.SQLALCHEMY_DATABASE_URI
    except Exception:
        return None
    prefix = "sqlite:///"
    if not uri.startswith(prefix):
        return None
    path = uri.removeprefix(prefix)
    if not path or path == ":memory:":
        return None
    return path


def _obter_gasto_mensal_sonnet() -> float:
    """Soma o ``custo_usd`` de chamadas Sonnet no mês corrente.

    Best-effort: se o banco/tabela não existem (ex.: testes), retorna 0.0.
    """
    db_path = _get_db_path()
    if not db_path or not Path(db_path).exists():
        return 0.0
    try:
        with sqlite3.connect(db_path) as conn:
            row = conn.execute(
                """
                SELECT COALESCE(SUM(custo_usd), 0.0)
                FROM classifier_metrics
                WHERE modelo LIKE 'claude-sonnet%'
                  AND strftime('%Y-%m', chamada_em) = strftime('%Y-%m', 'now')
                """
            ).fetchone()
            return float(row[0]) if row else 0.0
    except sqlite3.Error:
        return 0.0


def _registrar_metrica(
    modelo: str,
    prompt_versao: str,
    resultado: Optional["ResultadoClassificacao"],
    escalado: bool,
    motivo_escalada: Optional[str],
    custo_usd: float,
    latencia_ms: int,
    texto_hash: str,
) -> None:
    """Insere uma linha em ``classifier_metrics``. Best-effort.

    Erros de SQLite (banco ausente, tabela ausente, lock) são silenciados
    — a classificação não pode falhar por causa da telemetria.
    """
    db_path = _get_db_path()
    if not db_path or not Path(db_path).exists():
        return
    try:
        with sqlite3.connect(db_path) as conn:
            conn.execute(
                """
                INSERT INTO classifier_metrics (
                    modelo, prompt_versao, subpilar, tipo, confianca,
                    escalado, motivo_escalada, custo_usd, latencia_ms, texto_hash
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    modelo,
                    prompt_versao,
                    resultado.subpilar if resultado else None,
                    resultado.tipo if resultado else None,
                    resultado.confianca if resultado else None,
                    1 if escalado else 0,
                    motivo_escalada,
                    custo_usd,
                    latencia_ms,
                    texto_hash,
                ),
            )
            conn.commit()
    except sqlite3.Error:
        pass


def _calcular_custo(usage, modelo: str, batch: bool = False) -> float:
    """Calcula custo USD da chamada a partir do ``usage`` do SDK.

    Args:
        usage: Objeto ``Usage`` do Anthropic SDK com campos
            ``input_tokens``, ``output_tokens``,
            ``cache_creation_input_tokens``, ``cache_read_input_tokens``.
        modelo: ID do modelo, para consulta em ``PRICING_USD_PER_MTOK``.
        batch: Se ``True``, aplica o desconto de 50% da Message Batches API
            (Anthropic cobra metade do preço normal por item de batch).

    Returns:
        Custo total da chamada em USD. ``0.0`` se o modelo não está na
        tabela de preços (ex.: modelo novo ainda não cadastrado).
    """
    if modelo not in PRICING_USD_PER_MTOK:
        return 0.0
    p = PRICING_USD_PER_MTOK[modelo]
    inp = (getattr(usage, "input_tokens", 0) or 0) * p["input"] / 1_000_000
    out = (getattr(usage, "output_tokens", 0) or 0) * p["output"] / 1_000_000
    cc = (getattr(usage, "cache_creation_input_tokens", 0) or 0) * p["cache_creation"] / 1_000_000
    cr = (getattr(usage, "cache_read_input_tokens", 0) or 0) * p["cache_read"] / 1_000_000
    total = inp + out + cc + cr
    return total * 0.5 if batch else total


# ── Chamada Claude com retry exponencial ─────────────────────────────────


def _build_system_blocks(empresa_setor: Optional[str] = None) -> list[dict]:
    """Monta os blocos de ``system`` com ``cache_control`` (CP-cache).

    - **Bloco 1**: o prompt do classificador (``classifier_v3_prompt.md``) —
      estático e global; cacheia para TODAS as chamadas.
    - **Bloco 2**: material de referência (dicionário + casos-limite, via
      ``_build_referencia``) — estático por setor; cacheia por setor.

    Dois ``cache_control: ephemeral`` (a API permite até 4 breakpoints/req;
    usamos 2). Manter o breakpoint no bloco 1 deixa os ~7,5k tok do prompt
    compartilhados entre setores; o bloco 2 só re-escreve o incremento por
    setor. O cache é prefix-match (``tools → system → messages``): por isso
    o material estável fica no system, ANTES do user (volátil).

    Args:
        empresa_setor: Setor de negócio, para o dicionário setorial.

    Returns:
        Lista de blocos de texto prontos para o parâmetro ``system``.
    """
    blocks: list[dict] = [
        {
            "type": "text",
            "text": _carregar_prompt(),
            "cache_control": {"type": "ephemeral"},
        }
    ]
    referencia = _build_referencia(empresa_setor)
    if referencia:
        blocks.append(
            {
                "type": "text",
                "text": referencia,
                "cache_control": {"type": "ephemeral"},
            }
        )
    return blocks


def _call_claude_with_retry(
    system_blocks: list[dict],
    user_msg: str,
    modelo: str,
    max_tokens: int = MAX_TOKENS,
    temperature: Optional[float] = None,
):
    """Chama o Claude com retry exponencial para 429 e 5xx.

    Backoff: 2, 4, 8, 16, 32 segundos (5 tentativas no total). Erros
    4xx não-429 (auth, bad request, etc.) levantam imediatamente sem
    retry — não vale insistir.

    Args:
        system_blocks: Blocos de ``system`` já montados (``_build_system_blocks``).
        user_msg: Mensagem já construída para o role ``user``.
        modelo: ID do modelo (``HAIKU_MODEL`` ou ID do Sonnet).
        max_tokens: Teto de saída. Default ``MAX_TOKENS`` (2048) p/ a classificação
            (saída minúscula); a GERAÇÃO de pesquisa passa um valor maior, pois N
            perguntas (enunciado+porque+opcoes) estouram 2048 e truncam o JSON.

    Returns:
        Objeto ``Message`` do SDK (com ``.content`` e ``.usage``).

    Raises:
        RuntimeError: Se todas as 5 tentativas falharem.
        anthropic.APIStatusError: Para erros 4xx não-429.
    """
    client = _get_client()

    last_err: Optional[Exception] = None
    # temperature=None → omite o kwarg (mantém o default do SDK; classificação e
    # geração seguem idênticas). Só o ORIGEM passa um valor baixo p/ estabilidade.
    extra = {} if temperature is None else {"temperature": temperature}
    for attempt in range(MAX_RETRIES):
        try:
            resp = client.messages.create(
                model=modelo,
                max_tokens=max_tokens,
                system=system_blocks,
                messages=[{"role": "user", "content": user_msg}],
                **extra,
            )
            return resp
        except anthropic.RateLimitError as exc:
            last_err = exc
            delay = BASE_DELAY_SECONDS * (2**attempt)
            logger.info(
                f"[classifier:{modelo}] rate limit (429), tentativa "
                f"{attempt + 1}/{MAX_RETRIES}, aguardando {delay}s..."
            )
            time.sleep(delay)
        except anthropic.APIStatusError as exc:
            if exc.status_code >= 500:
                last_err = exc
                delay = BASE_DELAY_SECONDS * (2**attempt)
                logger.warning(
                    f"[classifier:{modelo}] erro {exc.status_code}, tentativa "
                    f"{attempt + 1}/{MAX_RETRIES}, aguardando {delay}s..."
                )
                time.sleep(delay)
            else:
                raise

    raise RuntimeError(
        f"Classificador falhou após {MAX_RETRIES} tentativas. Último erro: {last_err}"
    )


# ── Parse + validação da resposta ────────────────────────────────────────

_FENCE_OPEN = re.compile(r"^\s*```(?:json)?\s*", re.IGNORECASE)
_FENCE_CLOSE = re.compile(r"\s*```\s*$")


def _reparar_json_truncado(s: str) -> Optional[dict]:
    """Tenta reparar JSON truncado (B5 CP-0).

    Causa real do bug observado em produção: respostas longas com
    ``justificativa_curta`` extensa estouravam ``max_tokens`` antes do
    modelo fechar a string + objeto. Resultado: ``json.loads`` levanta.

    Estratégia: tenta heurísticas comuns (fechar string aberta, fechar
    objeto). Devolve dict parseado ou ``None`` se nada funcionou. Quem
    chama deve manter a justificativa parcial (não-bloqueante).
    """
    s = s.strip()
    if not s:
        return None
    # Tenta append de chars que provavelmente fecham a estrutura truncada.
    for suffix in ('"}', '"\n}', "}", '"\n}'):
        try:
            return json.loads(s + suffix)
        except json.JSONDecodeError:
            continue
    # Última heurística: corta tudo depois da última `,` razoável e fecha.
    last_comma = s.rfind(",")
    if last_comma > 0:
        try:
            return json.loads(s[:last_comma] + "\n}")
        except json.JSONDecodeError:
            pass
    return None


# Extração por regex como último fallback. Os campos de DECISÃO (subpilar/tipo/
# confianca) são enum/número — não contêm aspas, então a regex os recupera mesmo
# quando o ``json.loads`` quebra por aspas duplas internas na ``justificativa_curta``
# (o modelo cita o review com ``"``) — caso que ``_reparar_json_truncado`` não cobre
# (sua heurística de última vírgula cai DENTRO da prosa rica em vírgula).
_RE_SUBPILAR = re.compile(r'"subpilar"\s*:\s*"([^"]+)"')
_RE_TIPO = re.compile(r'"tipo"\s*:\s*"([^"]+)"')
_RE_CONFIANCA = re.compile(r'"confianca"\s*:\s*([0-9]*\.?[0-9]+)')
_RE_JUSTIFICATIVA = re.compile(r'"justificativa_curta"\s*:\s*"(.*)', re.DOTALL)


def _extrair_campos_regex(s: str) -> Optional[dict]:
    """Extrai os campos por regex quando o JSON é irrecuperável.

    Recupera ``subpilar``/``tipo``/``confianca`` (enum/número, à prova de aspas)
    e trata ``justificativa_curta`` como best-effort (a prosa pode estar truncada
    ou conter aspas internas). Devolve ``None`` se nem subpilar nem tipo aparecem.
    """
    msub, mtipo = _RE_SUBPILAR.search(s), _RE_TIPO.search(s)
    if not msub or not mtipo:
        return None
    out: dict = {"subpilar": msub.group(1), "tipo": mtipo.group(1)}
    mconf = _RE_CONFIANCA.search(s)
    if mconf:
        out["confianca"] = mconf.group(1)
    mjust = _RE_JUSTIFICATIVA.search(s)
    if mjust:
        # best-effort: tira fence/chave de fechamento e aspas órfãs do fim.
        txt = mjust.group(1).strip().rstrip("`").strip().rstrip("}").strip().rstrip('"').strip()
        out["justificativa_curta"] = txt
    return out


def _parse_response(raw: str, modelo: str = HAIKU_MODEL) -> ResultadoClassificacao:
    """Faz parse, valida e clampa a resposta do Claude."""
    cleaned = _FENCE_OPEN.sub("", raw)
    cleaned = _FENCE_CLOSE.sub("", cleaned).strip()

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        data = _reparar_json_truncado(cleaned)
        if data is None:  # repair falhou (ex.: aspas internas) → tenta regex
            data = _extrair_campos_regex(cleaned)
        if data is None:
            raise ValueError(f"Resposta do classificador não é JSON válido: {raw[:200]!r}") from exc

    # Type-guard: o modelo às vezes devolve um array JSON (``[{...}]``) ou outro
    # tipo não-objeto — ``json.loads`` aceita, mas ``.get`` abaixo estouraria
    # AttributeError, que escapa do reroll (que só captura ValueError). Levanta
    # ValueError aqui para que o reroll/escalada Sonnet tratem como erro de formato.
    if not isinstance(data, dict):
        raise ValueError(
            f"Resposta do classificador não é um objeto JSON "
            f"(tipo {type(data).__name__}): {raw[:200]!r}"
        )

    subpilar = data.get("subpilar")
    if subpilar not in SUBPILARES_VALIDOS:
        raise ValueError(
            f"subpilar inválido: {subpilar!r}. Esperado um de {sorted(SUBPILARES_VALIDOS)}"
        )

    tipo = data.get("tipo")
    # O modelo às vezes emite 'misto'/'misto_conversivel'/'misto_com_destaque...'
    # como rótulo de tipo (a palavra 'misto' aparece no prompt). Na semântica PDPA
    # misto ≡ conversível → normaliza antes de validar (rede de segurança 1-linha).
    if isinstance(tipo, str) and tipo.startswith("misto"):
        tipo = "conversivel"
    if tipo not in TIPOS_VALIDOS:
        raise ValueError(f"tipo inválido: {tipo!r}. Esperado um de {sorted(TIPOS_VALIDOS)}")

    # Restrição rígida: sem_lastro ↔ inativo (XOR vale → inconsistente)
    if (subpilar == "sem_lastro") != (tipo == "inativo"):
        raise ValueError(
            f"Restrição violada: subpilar={subpilar!r} e tipo={tipo!r} — "
            "'sem_lastro' e 'inativo' devem aparecer sempre juntos."
        )

    confianca_raw = data.get("confianca", 0.5)
    try:
        confianca = float(confianca_raw)
    except (TypeError, ValueError):
        confianca = 0.5
    confianca = max(0.0, min(1.0, confianca))

    justificativa = str(data.get("justificativa_curta", "")).strip()

    # Frente Jornada: etapa é LENIENT — só presente quando a chamada pediu (jornada
    # injetada). Nunca levanta: etapa malformada vira None e a classificação de subpilar
    # (load-bearing) segue íntegra. A validação contra a jornada da empresa é na escrita.
    etapa_raw = data.get("etapa")
    etapa = (
        str(etapa_raw).strip().lower() if isinstance(etapa_raw, str) and etapa_raw.strip() else None
    )
    etapa_conf = None
    if etapa is not None:
        try:
            etapa_conf = max(0.0, min(1.0, float(data.get("etapa_confianca", 0.5))))
        except (TypeError, ValueError):
            etapa_conf = 0.5

    return ResultadoClassificacao(
        subpilar=subpilar,
        tipo=tipo,
        confianca=confianca,
        justificativa=justificativa,
        modelo=modelo,
        etapa=etapa,
        etapa_confianca=etapa_conf,
    )


# ── Classificação por modelo (1 call) ────────────────────────────────────


def _classificar_com_modelo(
    system_blocks: list[dict], user_msg: str, modelo: str
) -> tuple[ResultadoClassificacao, float, int]:
    """Faz UMA chamada ao modelo e devolve (resultado, custo_usd, latencia_ms)."""
    t0 = time.time()
    resp = _call_claude_with_retry(system_blocks, user_msg, modelo)
    latencia_ms = int((time.time() - t0) * 1000)
    raw = resp.content[0].text.strip()
    resultado = _parse_response(raw, modelo=modelo)
    custo = _calcular_custo(getattr(resp, "usage", None), modelo)
    return resultado, custo, latencia_ms


def montar_params_classificacao(
    texto: str,
    modelo: str,
    empresa_nome: Optional[str] = None,
    empresa_setor: Optional[str] = None,
    fonte_tipo: Optional[str] = None,
    local_nome: Optional[str] = None,
    local_tipo: Optional[str] = None,
    etapas: Optional[list] = None,
) -> dict:
    """Monta os ``params`` de UMA request de classificação (Messages/Batches).

    Reusa exatamente os builders do caminho serial (``_build_system_blocks`` +
    ``_build_user_prompt``) e o mesmo truncamento (``MAX_TEXTO_CHARS``) — o batch
    NÃO reescreve prompt. O ``system`` carrega o ``cache_control: ephemeral``,
    então itens do mesmo setor compartilham o prefixo cacheado.

    Returns:
        Dict pronto para ``{"custom_id": ..., "params": <este dict>}`` no batch,
        ou para ``client.messages.create(**<este dict>)`` no serial.
    """
    texto_truncado = texto[:MAX_TEXTO_CHARS] if len(texto) > MAX_TEXTO_CHARS else texto
    return {
        "model": modelo,
        "max_tokens": MAX_TOKENS,
        "system": _build_system_blocks(empresa_setor),
        "messages": [
            {
                "role": "user",
                "content": _build_user_prompt(
                    texto=texto_truncado,
                    empresa_nome=empresa_nome,
                    empresa_setor=empresa_setor,
                    fonte_tipo=fonte_tipo,
                    local_nome=local_nome,
                    local_tipo=local_tipo,
                    etapas=etapas,
                ),
            }
        ],
    }


# ── Fallback de parse: Haiku esgotou → Sonnet 1× ─────────────────────────


def _erro_passageiro(exc: BaseException) -> bool:
    """Erro de transporte que pode sumir sozinho (vale tentar de novo noutra rodada).

    Passageiro: ``RuntimeError`` de ``_call_claude_with_retry`` (429/5xx/529 com as 5 tentativas
    esgotadas — é o único RuntimeError que ele levanta), queda de rede/timeout
    (``APIConnectionError``, que inclui ``APITimeoutError``), e ``APIStatusError`` 429 ou ≥500.
    Permanente: os demais ``APIStatusError`` (404 de modelo aposentado, 400, 401, 403...).
    Desconhecido: passageiro — na dúvida não condena (fica NULL e volta à fila, com log ERROR).
    """
    if isinstance(exc, anthropic.APIStatusError):
        return exc.status_code == 429 or exc.status_code >= 500
    return True


def _fallback_parse_sonnet(
    *,
    system_blocks: list[dict],
    user_msg: str,
    custo_haiku: float,
    lat_haiku: int,
    texto_hash: str,
    ultimo_parse_err: Optional[Exception],
) -> ResultadoClassificacao:
    """Escala pro Sonnet quando o loop de parse/validação do Haiku esgotou.

    Acionado **só** quando o Haiku falhou ``HAIKU_PARSE_RETRIES`` vezes com erro
    de parse/validação (``ValueError``) — modo de falha sistemático, ex.: o Haiku
    devolve um TIPO (``conversivel``) no campo ``subpilar``, que rerolar não
    corrige. Diferente da escalada-por-confiança (essa parte de um resultado
    Haiku VÁLIDO porém de baixa confiança); aqui não há resultado nenhum.

    Mesmos guard-rails da escalada-por-confiança:

    - **Kill-switch** (``CLASSIFIER_ESCALATION_ENABLED=false``): não escala —
      levanta como antes (semântica "Haiku-only" literal).
    - **Teto de custo** (``CLASSIFIER_MONTHLY_BUDGET_USD``): se o gasto Sonnet do
      mês já estourou, não escala — registra e levanta.

    Distingue explicitamente as duas causas de ``raise`` (custo vs. modelo errando)
    no texto da exceção E em ``classifier_metrics`` (``motivo_escalada``), para
    serem rastreáveis nos logs:

    - ``parse_fallback_budget_estourado`` — não escalou por teto de custo.
    - ``parse_fallback_sonnet_invalido`` — Sonnet também produziu inválido.

    Returns:
        ``ResultadoClassificacao`` do Sonnet (``escalado=True``, métrica
        ``motivo_escalada="parse_fallback"``).

    Raises:
        ValueError: Se a escalada está desligada, o orçamento estourou, o
            próprio Sonnet devolveu classificação inválida, ou a chamada ao
            Sonnet falhou no transporte de forma PERMANENTE (4xx, ex. 404 de
            modelo aposentado: ``parse_fallback_sonnet_transporte``).
        Exception: erro de transporte PASSAGEIRO (``_erro_passageiro``) propaga
            como veio — quem chama mantém o comentário na fila.
    """
    config = get_config()
    escalada_ligada = bool(getattr(config, "CLASSIFIER_ESCALATION_ENABLED", True))
    budget = float(getattr(config, "CLASSIFIER_MONTHLY_BUDGET_USD", 50.0))
    sonnet_model = modelo_sonnet()

    base = (
        f"Haiku não produziu classificação válida em {HAIKU_PARSE_RETRIES} "
        f"tentativas. Último erro Haiku: {ultimo_parse_err}"
    )

    # Kill-switch: mantém o comportamento anterior (não escala, levanta).
    if not escalada_ligada:
        raise ValueError(f"{base} (escalada desligada).")

    # Teto de custo: idem escalada-por-confiança — não escala se o mês estourou.
    gasto_mes = _obter_gasto_mensal_sonnet()
    if gasto_mes >= budget:
        _registrar_metrica(
            modelo=HAIKU_MODEL,
            prompt_versao=PROMPT_VERSAO,
            resultado=None,
            escalado=False,
            motivo_escalada="parse_fallback_budget_estourado",
            custo_usd=custo_haiku,
            latencia_ms=lat_haiku,
            texto_hash=texto_hash,
        )
        raise ValueError(
            f"parse_fallback_budget_estourado: {base}; orçamento Sonnet do mês "
            f"esgotado ({gasto_mes:.2f} >= {budget:.2f}), não escalado."
        )

    # Escala pro Sonnet 1×. ValueError = Sonnet também inválido (parse/validação).
    # Erro de TRANSPORTE no resgate, dois destinos (log ERROR nos dois):
    # - PERMANENTE (404 de modelo aposentado e demais 4xx): vira ValueError → falha marcada.
    #   A marca é final (nenhum caminho automático relê ``falha-classificacao``).
    # - PASSAGEIRO (429/5xx/sobrecarga com retry esgotado, rede, timeout): propaga como antes
    #   → a pós-coleta mantém NULL e tenta de novo na próxima rodada. Uma sobrecarga não
    #   pode condenar de vez um comentário bom. Ver ``_erro_passageiro``.
    try:
        resultado_sonnet, custo_sonnet, lat_sonnet = _classificar_com_modelo(
            system_blocks, user_msg, sonnet_model
        )
    except ValueError as exc:
        _registrar_metrica(
            modelo=sonnet_model,
            prompt_versao=PROMPT_VERSAO,
            resultado=None,
            escalado=True,
            motivo_escalada="parse_fallback_sonnet_invalido",
            custo_usd=0.0,
            latencia_ms=0,
            texto_hash=texto_hash,
        )
        raise ValueError(
            f"parse_fallback_sonnet_invalido: fallback Sonnet também produziu "
            f"classificação inválida. {base} | Erro Sonnet: {exc}"
        ) from exc
    except Exception as exc:  # noqa: BLE001 — transporte; ver comentário acima
        passageiro = _erro_passageiro(exc)
        logger.error(
            f"[classifier] RESGATE SONNET FALHOU "
            f"({'passageiro, volta para a fila' if passageiro else 'permanente, marca falha'}) "
            f"modelo={sonnet_model} texto_hash={texto_hash}: "
            f"{type(exc).__name__}: {str(exc)[:200]}"
        )
        if passageiro:
            raise
        raise ValueError(
            f"parse_fallback_sonnet_transporte: resgate {sonnet_model} falhou "
            f"({type(exc).__name__}: {str(exc)[:200]}). {base}"
        ) from exc

    resultado_sonnet.escalado = True
    logger.warning(
        f"[classifier] parse_fallback → {sonnet_model} resgatou verbatim que o Haiku "
        f"invalidou em {HAIKU_PARSE_RETRIES} tentativas (sub={resultado_sonnet.subpilar})"
    )
    _registrar_metrica(
        modelo=HAIKU_MODEL,
        prompt_versao=PROMPT_VERSAO,
        resultado=None,
        escalado=False,
        motivo_escalada="parse_fallback",
        custo_usd=custo_haiku,
        latencia_ms=lat_haiku,
        texto_hash=texto_hash,
    )
    _registrar_metrica(
        modelo=sonnet_model,
        prompt_versao=PROMPT_VERSAO,
        resultado=resultado_sonnet,
        escalado=True,
        motivo_escalada="parse_fallback",
        custo_usd=custo_sonnet,
        latencia_ms=lat_sonnet,
        texto_hash=texto_hash,
    )
    resultado_sonnet.custo_usd = custo_haiku + custo_sonnet
    return resultado_sonnet


# ── API pública ──────────────────────────────────────────────────────────


def classificar(
    texto: str,
    empresa_nome: Optional[str] = None,
    empresa_setor: Optional[str] = None,
    fonte_tipo: Optional[str] = None,
    local_nome: Optional[str] = None,
    local_tipo: Optional[str] = None,
    etapas: Optional[list] = None,
) -> ResultadoClassificacao:
    """Classifica um verbatim com escalada Haiku→Sonnet opcional.

    Fluxo:

    1. Chama Haiku (com reroll ``HAIKU_PARSE_RETRIES`` em falha de parse).
    1a. Se o Haiku esgotar os rerolls com erro de parse/validação (modo
       sistemático, ex.: TIPO no campo ``subpilar``), escala pro Sonnet
       UMA vez como fallback (``_fallback_parse_sonnet``), respeitando
       kill-switch + teto de custo. Se o fallback não rodar ou também
       falhar, levanta ``ValueError``.
    2. Se ``confianca < CLASSIFIER_ESCALATION_THRESHOLD`` **e** o
       orçamento mensal de Sonnet ainda não estourou, chama Sonnet e
       devolve a resposta dele (marca ``escalado=True``).
    3. Senão, devolve a resposta do Haiku.
    4. Em qualquer caso, registra uma linha em ``classifier_metrics``
       (best-effort — erros de SQLite não derrubam a classificação).

    O texto é truncado em ``MAX_TEXTO_CHARS`` (4000) antes do envio à
    API — defesa técnica para evitar estouro de tokens. A persistência
    do verbatim no banco continua usando o texto íntegro.

    Args:
        texto: Verbatim cru (qualquer tamanho).
        empresa_nome: Nome da empresa para hint contextual no user prompt.
        empresa_setor: Setor de negócio para hint contextual + dicionário setorial.
        fonte_tipo: Tipo do conector (google, reclame_aqui, etc.) para hint.

    Returns:
        ``ResultadoClassificacao`` validada — campos ``modelo`` e
        ``escalado`` informam qual modelo respondeu.

    Raises:
        ValueError: Texto vazio/whitespace, resposta não-JSON, ou
            algum campo violando as restrições.
        RuntimeError: Se todas as 5 tentativas de retry falharem.
        anthropic.APIStatusError: Para erros 4xx não-429 (auth, etc.).
    """
    if not texto or not texto.strip():
        raise ValueError("texto vazio para classificar")

    texto_truncado = texto[:MAX_TEXTO_CHARS] if len(texto) > MAX_TEXTO_CHARS else texto
    # CP-cache: system = prompt (global) + referência (dicionário+casos, por setor),
    # ambos cacheados. User = só o volátil (hints + local + verbatim).
    system_blocks = _build_system_blocks(empresa_setor)
    user_msg = _build_user_prompt(
        texto=texto_truncado,
        empresa_nome=empresa_nome,
        empresa_setor=empresa_setor,
        fonte_tipo=fonte_tipo,
        local_nome=local_nome,
        local_tipo=local_tipo,
        etapas=etapas,
    )
    texto_hash = hashlib.sha1(texto_truncado.encode("utf-8")).hexdigest()[:16]

    # 1) Chamada Haiku — com reroll em falha de parse/validação (não-determinismo
    # em verbatins vagos). 429/5xx já têm retry próprio em _call_claude_with_retry.
    resultado = None
    custo_haiku, lat_haiku = 0.0, 0
    ultimo_parse_err: Optional[Exception] = None
    for tentativa in range(HAIKU_PARSE_RETRIES):
        try:
            resultado, custo_haiku, lat_haiku = _classificar_com_modelo(
                system_blocks, user_msg, HAIKU_MODEL
            )
            break
        except ValueError as exc:
            ultimo_parse_err = exc
            logger.warning(
                f"[classifier:haiku] parse/validação falhou "
                f"({tentativa + 1}/{HAIKU_PARSE_RETRIES}): {str(exc)[:120]}"
            )
    if resultado is None:
        # Modo de falha SISTEMÁTICO (não transiente): o Haiku põe um TIPO no campo
        # subpilar (ex.: "conversivel", que só aceita A1..Pa3/sem_lastro) e rerolar
        # o Haiku falha igual — o reroll só conserta JSON truncado/aspas internas.
        # Fallback: escalar pro Sonnet UMA vez, respeitando os mesmos guard-rails da
        # escalada-por-confiança (kill-switch + teto de custo mensal). NÃO normalizamos
        # subpilar inválido aqui: o subpilar real se perderia, seria chute.
        resultado_final = _fallback_parse_sonnet(
            system_blocks=system_blocks,
            user_msg=user_msg,
            custo_haiku=custo_haiku,
            lat_haiku=lat_haiku,
            texto_hash=texto_hash,
            ultimo_parse_err=ultimo_parse_err,
        )
        return resultado_final

    # 2) Decisão de escalada
    config = get_config()
    threshold = float(getattr(config, "CLASSIFIER_ESCALATION_THRESHOLD", 0.6))
    budget = float(getattr(config, "CLASSIFIER_MONTHLY_BUDGET_USD", 50.0))
    escalada_ligada = bool(getattr(config, "CLASSIFIER_ESCALATION_ENABLED", True))
    sonnet_model = modelo_sonnet()

    motivo_escalada: Optional[str] = None
    custo_sonnet = 0.0
    lat_sonnet = 0
    resultado_final = resultado

    if escalada_ligada and resultado.confianca < threshold:
        gasto_mes = _obter_gasto_mensal_sonnet()
        if gasto_mes >= budget:
            motivo_escalada = "budget_exceeded"
            logger.info(
                f"[classifier] confianca={resultado.confianca:.2f} < {threshold:.2f} "
                f"mas orçamento Sonnet do mês esgotado ({gasto_mes:.2f} >= {budget:.2f}); "
                f"mantendo resposta Haiku."
            )
        else:
            try:
                resultado_sonnet, custo_sonnet, lat_sonnet = _classificar_com_modelo(
                    system_blocks, user_msg, sonnet_model
                )
                resultado_sonnet.escalado = True
                resultado_final = resultado_sonnet
                motivo_escalada = "confianca_baixa"
                logger.info(
                    f"[classifier] escalado para {sonnet_model}: "
                    f"Haiku conf={resultado.confianca:.2f} → "
                    f"Sonnet conf={resultado_sonnet.confianca:.2f} "
                    f"(sub {resultado.subpilar}→{resultado_sonnet.subpilar})"
                )
            except Exception as exc:  # noqa: BLE001
                # Falha na escalada NÃO derruba a classificação — fica com Haiku, abaixo do
                # limiar. Mas não é silêncio: log ERROR com tag fixa (contável no log do
                # Render) e o resultado carrega ``escalada_falhou`` para quem o consome.
                motivo_escalada = f"escalada_falhou:{type(exc).__name__}"
                resultado.escalada_falhou = type(exc).__name__
                logger.error(
                    f"[classifier] ESCALADA SONNET FALHOU modelo={sonnet_model} "
                    f"texto_hash={texto_hash} conf_haiku={resultado.confianca:.2f}: "
                    f"{type(exc).__name__}: {str(exc)[:200]}; ficando com Haiku."
                )

    # 3) Persistir métricas (best-effort)
    _registrar_metrica(
        modelo=HAIKU_MODEL,
        prompt_versao=PROMPT_VERSAO,
        resultado=resultado,
        escalado=False,
        motivo_escalada=motivo_escalada if resultado_final is resultado else None,
        custo_usd=custo_haiku,
        latencia_ms=lat_haiku,
        texto_hash=texto_hash,
    )
    if resultado_final is not resultado:
        _registrar_metrica(
            modelo=sonnet_model,
            prompt_versao=PROMPT_VERSAO,
            resultado=resultado_final,
            escalado=True,
            motivo_escalada="confianca_baixa",
            custo_usd=custo_sonnet,
            latencia_ms=lat_sonnet,
            texto_hash=texto_hash,
        )

    resultado_final.custo_usd = custo_haiku + custo_sonnet
    return resultado_final
