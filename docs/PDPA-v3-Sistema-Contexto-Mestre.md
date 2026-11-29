# PDPA v3 · Sistema — Contexto Mestre (outubro/2026 · atualizado 21/out)

> **Documento de bootstrap do projeto.** Leia primeiro a cada sessão. Irmão do
> `PDPA-Loyall-Contexto-Mestre.md` (comercial/método); este cobre o **sistema**.
> Manutenção: atualizar ao fim de cada sessão com decisões novas.
>
> ⚠️ **Os dois Contexto-Mestre precisam viver no `docs/` do repositório.** Em
> 26/ago o agente de código trabalhava com uma cópia de 18/ago (§4.48) enquanto a
> versão corrente ia até §4.58 — quatro fatias de diferença. É a §18 do
> `CLAUDE.md`: o documento que orienta a próxima sessão não estava onde a próxima
> sessão lê.
>
> **Estado em 21/out:** prod em **`2e27cae`** (`/healthz` 19/10). O Avaliador deixou de dar
> veredito: virou **balizador de marcas** (`avaliador-v25-marcas`, formato 3), 87 perguntas de
> presença do capítulo 17 do Manual, respondidas com trecho conferido ou "não está". Estabilidade
> medida no site da Loyall em treze leituras, 74 marcas conferidas à mão (74 certas). A **v26**
> (Manual v12 com seis marcas reescritas e o conferidor que aceita emenda e elisão) está em
> `feat/avaliador-v12-conferidor`, a mergear. Tudo em §4.68.
>
> **Estado em 17/out (noite):** prod em **`145d7a9`** (`/healthz` 17/10 18:53). O Avaliador
> trocou a forma da saída: **um veredito por subpilar** (Sim, Parcial, Não) no lugar de forte,
> falta e melhorar, com a peça situada, achados que atravessam, contradição interna, Lastro,
> posições vagas e placar (`avaliador-v21-veredito`, sete chamadas). Duas medições: o "Não só
> para ausência" e o Lastro específico funcionaram; **zero "Sim"** e **achado repetindo
> veredito** não se moveram por redação, e a frente fecha aí (a questão do Sim vai para o
> método). Fatia 4, a limpeza do formato antigo, em `3f146f7` (a mergear). Tudo em §4.67.
>
> **Estado em 16/out (noite):** prod em **`bb6121b`** (`/healthz` 16/10 22:17). Horário do
> app em Brasília na tela e no impresso (`6c58d42`). Contradição forte × falta no P2 do
> keynote: três tentativas no pedido (`0517adb`, `05daf9b`, `2b01beb`), a terceira revertida
> (`bb6121b`); **o caminho do pedido está encerrado para este defeito**, que passa a item fixo
> da conferência humana. Apagar leitura no Avaliador (`f9cadd5`). Tudo em §4.66; trava nova
> no §7: mudança no pedido se mede no alvo e fora dele.
>
> **Estado em 15/out (noite):** prod em **`b90875f`** (`/healthz` 15/10 20:21). Três
> consertos do Avaliador (§4.65): ligadura do PDF do Keynote e do Pages (`0aae9ee`), 403
> separado de senha sem o app se passar por navegador (`b90875f`) e coerência do forte no
> pedido (`0517adb`, Live no deploy de `63c3f69`, 15/10 21:00; resultado em §4.66). Trava nova no §7: número previsto em especificação se mede antes de construir.
>
> **Estado em 15/out (manhã):** prod em **`2fb4974`** (`/healthz` 15/10 10:21, `"pdftotext":
> true`). O Avaliador ganhou **três entradas e quatro consertos de
> leitura** (§4.64): endereço de página pública, Word (.docx), PDF lido por dois
> extratores com recusa de texto colado ou ilegível, forte garantido entre os três itens
> e títulos achados pelas maiúsculas. Cinco branches empilhadas, merge FF pelo Alexandre
> uma por vez, cada SHA conferido no `/healthz` (15/10: `d0bd1cb` 08:29, `f09f701`
> 09:30, `b73e2ad` 09:37, `2e2aba1` 09:56, `2fb4974` 10:21). Três travas novas
> no §7: mudança no pedido só vale medida por leitura paga; uma leitura por peça;
> varredura local exclui arquivo de cliente vetado ANTES de abrir.
>
> **Estado em 13/out:** prod em **`a8a04fc`** · suíte 2044. Entrou o **Avaliador de
> documentos** (§4.63), aba do Explorar **só para admin**, desligada até o Alexandre
> definir `AVALIADOR_TETO_MENSAL_USD` no Render (decidido: US$ 20 **por empresa**).
> Especificação em `docs/AVALIADOR_ESPECIFICACAO.md` (v2, o que está em prod). Quatro
> travas novas no §7: exemplo de pedido não sai da peça de teste; resultado pago não
> se descarta por falha de etapa posterior; reverter código com migration nova
> mantém o arquivo da migration; peça de gabarito é lida por pessoa antes de a
> ferramenta rodar nela, uma vez só.
>
> **Estado em 03/set:** prod em **`63373eb`** (doc-only desde `de16101`) · suíte
> 1881. Cadastrado o **Grupo BEXP** (empresa 27), e a coleta de RA expôs **dois
> defeitos** (§4.60): o roteamento genérico ignora `ra_modo` e manda RA para o
> scorecard, e o checkbox "coletar automaticamente" **não tem `name`** — nunca
> submete. Correção de dado registrada em §4.60.3; nova trava no §7
> (*checkbox sem `name` faz o formulário parecer salvo*). **Nenhuma correção de
> código feita** — as duas propostas estão em aberto, e a decisão de método
> travada é: **consertar a TELA, não ramificar `coletar()`**.
>
> **Estado em 26/ago:** prod em **`de16101`** · suíte 1881. Nasceu o **`CLAUDE.md`**
> na raiz do repositório (`87e07b0`) — práticas de trabalho, 19 seções, cada uma
> com o incidente que a gerou. Este documento descreve **estado**; o `CLAUDE.md`
> descreve **como trabalhar**. Cadastrada a empresa 25 (Laboratório Marcelo
> Magalhães, 13 unidades em Recife/RMR, 489 verbatins) — e o cadastro revelou
> **cinco defeitos empilhados** (§4.59).
>
> **Estado em 24/ago:** a **aba Perguntas fechada** — abre com a leitura no topo
> (§4.58.1) e as 25 células apontam para ela em vez de reexplicá-la (§4.58.2).
> Fecharam também a **ferida interna do pilar** declarada em sete superfícies
> (§4.56) e as **três camadas da mesma régua** (§4.57).
>
> ⚠️ **O fio das sessões de 21-26/ago:** o mesmo defeito reapareceu **cinco vezes**
> em superfícies diferentes — duas réguas para o mesmo objeto, convivendo até
> alguém ler a página inteira na sequência. As travas que isso comprou estão no
> §7: **régua compara número, não rótulo** · **copy compara faixa, não limiar** ·
> **frente que toca exibição varre tela E impresso** · **uma página usa um critério
> único de nomeação** · **a régua tem grãos, e o inventário é por grão**.
>
> **Estado em 22/ago:** `55cd2f5` — os quatro defeitos do Parecer fechados (§4.55),
> camada $0 mais o passo 2 pago (prompt v1.8, R$ 0,34 no teto).
>
> **Estado em 21/ago:** `2fba18d` — exibição da aba Perguntas (§4.52), staleness
> canonizada em 3 fatias (§4.53), o gargalo entrando na aba (§4.54).
> ⚠️ **A lição mais cara da sessão:** duas fatias inteiras (3B e 4) nasceram de um
> diagnóstico errado — comparei "18 detratores" de A2 (base 31) com os 6.523
> verbatins da empresa e declarei fóssil. Não havia fóssil. O scan **texto × dado**
> fechou em um turno o que o hash não fechou em três (§4.53.1).
>
> **Estado em 20/ago:** `2562b5b` — a **Jornada do Cliente** construída e provada
> em prod num dia (§4.51), backfill de 4.776 verbatins por ~US$ 1,50.
>
> **Estado em 07/ago:** prod em `223e809`.
>
> **Estado em 22/ago:** `55cd2f5` — os quatro defeitos do Parecer fechados (§4.55),
> camada $0 mais o passo 2 pago (prompt v1.8, R$ 0,34 no teto).
>
> **Estado em 21/ago:** `2fba18d` — exibição da aba Perguntas (§4.52), staleness
> canonizada em 3 fatias (§4.53), o gargalo entrando na aba (§4.54).
> ⚠️ **A lição mais cara da sessão:** duas fatias inteiras (3B e 4) nasceram de um
> diagnóstico errado — comparei "18 detratores" de A2 (base 31) com os 6.523
> verbatins da empresa e declarei fóssil. Não havia fóssil. O scan **texto × dado**
> fechou em um turno o que o hash não fechou em três (§4.53.1).
>
> **Estado em 20/ago:** `2562b5b` — a **Jornada do Cliente** construída e provada
> em prod num dia (§4.51), backfill de 4.776 verbatins por ~US$ 1,50.
>
> **Estado em 07/ago:** prod em `223e809`. Sessão de 06-07/ago: **REFORMA DA
> COLETA DE RA** (§4.27, 11 SHAs) — a pergunta "precisamos trazer a conversa,
> ou só a abertura?" derrubou metade da arquitetura de coleta. Mais o gate de
> maturidade (§4.28), a régua na aba RA (§4.29) e o fim da falha silenciosa
> (§4.30). ⚠️ Crédito do Apify ZERADO — probes de 05/ago custaram ~R$1.600
> (ver trava no §7); go-live do cron de aberturas bloqueado até repor.
>
> **Estado em 03/ago (sessão anterior):** prod estável em `287bcc3`. Sessão de VALIDAÇÃO
> pré-apresentação (Localiza, 04/08) após 10 dias sem toque. Nada havia subido
> no intervalo — só crons (scorecard RA semanal, sonda IA de 01/08).
> Quatro frentes fecharam: **unificação da regra de gargalo** (`6094c3e`,
> §4.21), **janela da coleta no Parecer** (`4b7479d`, §4.22), **Vitrine · RA
> informativo** (`7b918b4`, §4.24), **copy dos cards do Painel** (`9e0b51e`,
> §4.25), **copy por variante nos 6 cards do Painel** (`f54df95`, §4.26), e a
> **arquitetura real da coleta RA**
> desvendada por probe da API do Apify (§4.23 — achado de método, sem código).
> **O fio condutor da sessão:** quatro instâncias do MESMO erro — régua
> aplicada fora do contexto em que foi calibrada. Virou trava no §7.
> Adiados com diagnóstico fechado: manchete da capa (§6.8), citação × tema
> (§6.9), observabilidade da coleta (§6.10), corte por fonte (§6.11) e o
> desalinhamento faixa-do-Índice × régua-de-ratio (§6.12) e as dívidas de
> escala dos indicadores (§6.13).
>
> **Sessões anteriores (17-19/jul):** reforma da tela de pesquisa (Ondas 1+2),
> Visão Financeira C-Level v1+v2, frente de custo (4 cortes), tema declarado na
> pergunta, chave CRM por empresa.

---

## 1. O que é

**PDPA v3** = o sistema (web app) que operacionaliza o método PDPA da Loyall:
coleta manifestações de clientes (públicas e internas), classifica pela régua
dos 4 pilares / 12 subpilares, e entrega diagnóstico, confronto com o time,
leitura de profundidade (ORIGEM) e entregáveis comerciais (Parecer Loyall).

- **Stack:** Flask + SQLAlchemy + Postgres, server-rendered (Jinja + Tailwind +
  htmx; Chart.js). Deploy no **Render** (serviço `pdpa-web` + crons via
  Blueprint/render.yaml). Coletas via **Apify** (actors por fonte). LLM:
  Anthropic (classificação via Haiku em batch; síntese/temas via Sonnet),
  OpenAI e Google (sonda IA).
- **Empresas:** Club Med Brasil (**id 16**, case maduro) · Localiza (**id 17**,
  case comercial em curso) · Grupo Carbel · **Empresa Pesquisa - teste (id 18) =
  laboratório descartável** (dado de teste, pode sujar/limpar à vontade).
  Empresa 15 "Club Med" = lixo de teste (limpeza arquivada, sem urgência).
  **Probes de prod: usar id, nunca ilike** (o ilike pega a 15 primeiro).
- **/healthz** expõe o SHA em prod — juiz de todo deploy (SHA novo = build subiu;
  se houver migration, o preDeployCommand roda alembic). Deploy "started" ≠ live;
  regenerar entregável antes do SHA bater gera versão velha.
  URL: `https://pdpa-web.onrender.com/healthz`.

## 2. Como trabalhamos (protocolo das sessões)

- **Três papéis:** Alexandre (decisões de método e produto, testes de dono),
  o **assistente** (desenho conceitual, briefs, avaliação crítica), e o
  **"Code"** (outra instância Claude no repo, executa: read-only → propõe →
  branch → suíte verde → aguarda aprovação → merge FF + deploy → confirma SHA).
- **Comandos pro Code** vão em blocos de texto prontos pra colar. O Code NÃO
  tem acesso ao banco de prod nem ao dashboard do Render — probes de prod
  rodam no **Shell do Render** (Alexandre cola comandos python/flask; código
  python vai via `python << 'EOF' ... EOF`, nunca direto no bash).
  Flask CLI: `PYTHONPATH=. FLASK_APP=src.app:create_app python -m flask <cmd>`.
  Probe: `PYTHONPATH=. python3 << 'EOF' ... from src.utils.db import db_session ... EOF`.
- **Read-only amplo:** quando pedir um mapeamento grande, instruir o Code no topo
  a NÃO parar pra perguntar no meio, não propor fix, não criar branch — varrer
  tudo e voltar com UM report único. Senão ele para a cada passo.
- **Regra de ouro visual:** frente que mexe em tela/PDF = **preview com dados
  reais ANTES do merge**. O Code NÃO acessa prod, então "preview real" costuma
  ser **teste de dono do Alexandre** (na branch, ou logo após merge quando a
  mudança é aditiva e reversível).
- **Regra de precisão (prosa LLM):** precisão factual > força retórica; cada
  número com seu referente exato; nunca fundir métricas distintas.
- Alexandre pega bugs **usando o produto** e **desconfiando de número/regra que
  "parece uma coisa e é outra"**. Levar a sério qualquer estranhamento dele —
  foi assim que os achados desta sessão apareceram.
- **O assistente (Claude) tende a:** complicar/inflar, chutar nomes de tabela/
  coluna (errou 3× nesta sessão — deixar schema pro Code), e **misturar brief +
  perguntas no mesmo turno** (Alexandre reclamou 2×). CORRETO: brief FECHADO num
  bloco separado; perguntas noutro turno. Claude não tem relógio — não presumir
  horário/cansaço. **Validar contra DADO REAL antes de construir.** E não chamar
  de "não bug" o que, do ponto de vista de produto, é defeito a corrigir.

## 3. O método no sistema (vocabulário)

- **4 pilares / 12 subpilares:** Precisão (P1 Calibração da Promessa, P2
  Qualidade da Entrega, P3 Consistência), Disponibilidade (D1 Acessibilidade,
  D2 Eficácia Operacional, D3 Proatividade), Parceria (Pa1 Empatia Comercial,
  Pa2 Mutualidade, Pa3 Comprometimento), Aconselhamento (A1 Exemplo, A2
  Orientação, A3 Recomendação). **P/D = sistêmicos** (base; resolve-se no
  processo), **Pa/A = individuais** (topo; cultiva-se na relação).
- **Escala/valência canônica:** nota **1 a 5**. **5★ promotor · 4-3★
  conversível · 2-1★ detrator.** Não há escala variável — o método é sempre 1-5.
- **Verbatim:** manifestação classificada (subpilar + valência + confiança).
  **Ratio P/D** = promotores ÷ detratores, por subpilar/pilar, com faixas
  (crítico <0.5 → excelente). **Temas** por clustering (embeddings→UMAP→HDBSCAN→
  label Sonnet); precisam de VOLUME (uma pessoa sozinha não clusteriza).
- **Gargalo (REGRA CANÔNICA travada 16/jul):** o Lastro é jornada sequencial
  P→D→Pa→A. Gargalo = **primeiro pilar na ordem P→D→Pa→A que está CRÍTICO
  (<0.5)**; se nenhum crítico, o primeiro FRACO (0.5–1.0); se nenhum <1.0, None.
  **Crítico tem PRECEDÊNCIA sobre posição** (não é min-ratio!). Função canônica
  `gargalo_sequencial` (painel.py). Ratios Club Med prod: P 0.86 · D 0.34 ·
  Pa 9.99 · A 5.91 → gargalo = Disponibilidade (1º crítico). NÃO confundir
  "ferida Club Med = Pa2 Mutualidade" (isso é artefato do **RA isolado**; no
  diagnóstico completo Parceria satura). Não tirar método do peso de UMA fonte.
- **ORIGEM:** cadeia Essência → Significado → **Direção** → Caminho → Resultado
  (rename Propósito→Direção). Ruptura = elo vazio mais a montante; para no 1º
  elo cheio (teto da causa). Herança leva o IMPACTO, não o tema (forma degradada
  nomeada, tabela em `ORIGEM-estados-degradados.md`).
- **Grãos:** empresa → agrupamento → local. Verbatim empresa-wide = `local_id
  NULL` (rótulo "🏢 empresa"). RA é sempre empresa-wide.
- **Identidade / Pessoa:** `Pessoa` + `pessoa_identificador` (UNIQUE por tipo/
  fonte/external_id) + `pessoa_merges` (auditável). Reconciliação via
  `_reconciliar_pessoa` (email→fonte 'pesquisa'/lower; id_cliente→fonte 'crm'/
  strip; tipo `interno_consentido`). **Funde só por CHAVE ÚNICA (email/
  id_cliente), NUNCA por nome.** O **nome é só rótulo de exibição** — não funde e
  segue a regra "primeiro nome vence" (só preenche Pessoa que ainda não tem nome;
  import não sobrescreve nome existente, senão a mesma pessoa vira um nome por
  pesquisa). Pessoa identificada por chave mas SEM nome entra na lista de
  IDENTIFICADAS como **"(sem nome)"** — clicável, com diagnóstico próprio (é falta
  de rótulo, não de identidade). **"Anônimo" é outra coisa:** quem NÃO tem Pessoa
  (ou Pessoa tokenizada) — esse sim não é clicável. Não confundir os dois estados
  (corrigido 17/jul contra a tela real; o doc afirmava "anônimo" errado).
  A normalização é IDÊNTICA entre os canais
  (pesquisa-web e import) → mesma chave colapsa cross-fonte. LGPD no modelo.

## 4. O que está EM PROD

**Base histórica (até 10/jul):** Diagnóstico geral (Explorar: painel, ratios,
temas, heatmap, leaderboard, anomalias, concentração, Quadro dos Pilares,
governança, planos de ação); Pesquisas/Confronto; ORIGEM (motor + diagrama);
ReclameAqui como Caso vivo (actor blackfalcondata, 1 caso=1 verbatim, desfecho +
causa_resolvida, RA dois-modos scorecard/coortes); Reputação em IA (sonda mensal
ChatGPT+Gemini+Claude); Parecer Loyall (WeasyPrint, 4 atos, gate de maturidade,
retry+banner da síntese, "A voz em detalhe"); Vitrine v1 (Bloco A RA oficial +
Bloco B amostra, cortes de mercado); Índice de Propagação (raio × aceleração por
tema, 4 quadrantes); hardening (watchdog pós-coleta). Glossário 85 termos.

**Sessão 16/jul — o que subiu (todos Live, suíte verde):**

### 4.1 Módulo Pesquisas-coleta — 11 achados fechados
O canal de coleta reusou peças do RA; todo campo que o RA preenchia, a pesquisa
deixava vazio → lixo. Fixes: dedup nota-only; subpilar NULL (←`subpilar_alvo`
determinístico); data NULL (←`respondente.criado_em`); botão modelo;
`Verbatim.respondente_id` FK + `Verbatim.pergunta_id` FK (fecha verbatim→
respondente→pesquisa; resolve o "0 respostas"); identidade `id_cliente` (`?c=`
carimbado). **11º — bug do gargalo** (min-ratio → regra sequencial canônica, §3).

### 4.2 Tela de respostas v2 + Mapa de Lastro
Régua é a estrutura, temas dentro. Por subpilar: valência + enunciado como
legenda + temas LIVE + citação. Mapa de Lastro (4 cards P→D→Pa→A + gargalo) em
partial compartilhado (`_mapa_lastro.html`) que Diagnóstico e v2 chamam.

### 4.3 Módulo Importar Verbatins — 5 fatias reconstruídas
Ancorado em **empresa**, gera Verbatim solto (sem respondente/pesquisa). Fatias:
(1) modelo com grão local/agrupamento; (2) fix do link do modo interno; (3)
**identidade unificada** (import passa por `_reconciliar_pessoa` — cruza com
pesquisa por pessoa); (4) **modelo por empresa** (dropdown FECHADO de local/
agrupamento da empresa + trava rating 1-5 + validação de data; `?empresa_id`
viaja no clique); (5) **guard do backend** (rejeita local desconhecido = pula a
linha + avisa — decisão (b): pular corrige via re-import; (a) cravaria grão
errado permanente pois `hash_dedup=fonte|autor|texto` não inclui local).
**Decisão:** locais cadastrados ANTES do import (empresa nova sem locais → cai
empresa-wide). Rótulo "PORQUÊ (INTERNO)" → "Justificativa".

### 4.4 Trava de reenvio (web)
`registrar_respostas` ganha `substituir_reenvio` (default False). **Só no canal
WEB** (`/p/<token>`): identificado reenviando à mesma pesquisa → SUBSTITUI (apaga
respondente + verbatins antigos via cascade — ORDEM: verbatins ANTES do
respondente, senão SET NULL orfana vivos). **Excel MANTÉM todas** (2 linhas da
mesma pessoa = trajetória/histórico, não reenvio). Anônimo = sem trava.
Cada onda = pesquisa nova → "mesma pessoa+pesquisa" = sempre reenvio.
Cinto UNIQUE parcial anti-corrida = 2ª fatia (não feita).

### 4.5 Lista de pesquisas: total + selo de pendência
Total = count(Respondente) (não verbatins — inflaria ×perguntas). Selo binário
"⏳ aguardando processamento" = verbatim com texto sem embedding (marcador
honesto — subpilar_null enganaria, pois nota nasce classificada). Fix da
proteção de exclusão (contava Resposta=0 na coleta → contar_respondentes).

### 4.6 Visão por recorte (Explorar) — 3 fatias + polimento
**Arquitetura:** Painel/Diagnóstico INTOCADOS (sustentam o Parecer). Nova aba
**"Pesquisas"** no Explorar = universo das pesquisas, funil de 3 níveis:
- **N1** seleção de pesquisas (checkbox, default NENHUMA, botão Aplicar, form GET
  `?pesquisas=`). Lista compacta colapsável.
- **N2** consolidado via `regua_pesquisas` (`com_enunciado=False` — pesquisas
  diferentes têm perguntas diferentes, a camada comum é subpilar/tema;
  `com_temas=True`). Mapa + régua + temas.
- **N3** `pessoas_das_pesquisas`: identificadas clicáveis (nome · nº verbatins ·
  nº PESQUISAS) ordenadas por volume + bloco anônimo consolidado (não clicável).
- **Funil coerente:** clicar numa pessoa carimba `?pesquisas=` → tela de pessoa
  RECORTADA (só verbatins dela naquelas pesquisas; header mostra só as fontes do
  recorte, não mente). Sem `?pesquisas=` → tela de pessoa PURA (cross-fonte
  total, mostra import + pesquisa + RA da pessoa). "Filtra em cima, filtra
  embaixo."
- **Motor:** `regua_recorte(filtro_verbatim, subpilares_fonte, com_temas,
  com_enunciado)` — genérico. `regua_pesquisa` (v2, 1 pesquisa) / `regua_pesquisas`
  (N pesquisas) / `regua_pessoa(resp_ids=None)` são callers. Partials
  compartilhados (`_mapa_lastro`, `_regua_detalhada` com branch temas|crus).
  Pessoa mostra verbatins CRUS (sem temas — não clusteriza); PII mascarado
  (identificador estruturado; nome preservado).
- **Polimento:** grid dos 4 pilares numa linha (Aconselhamento não quebra);
  colapso por pilar (`details/summary`, gargalo aberto) — em partial, vale pras
  duas telas (v2 + Explorar).
- **Convivência:** a tela de respostas v2 (dentro da pesquisa, COM perguntas) e a
  aba Pesquisas (no Explorar, SEM perguntas, multi-pesquisa) convivem.

### 4.7 Seeder de respostas identificadas
`scripts/seed_respostas_pesquisa.py --token <t> --n <N> --pct-identificados <P>`.
POSTa no endpoint real `/p/<token>` (passa por dedup/identidade/trava).
`--pct-identificados` (default 0 = tudo anônimo, comportamento original). IDs de
cruzamento fixos (CRUZA-01..05 + TESTE-CRUZA). Trava de reenvio → 1 resposta/
pessoa/pesquisa.

### 4.8 Bugs de tela + fluxo "espelhar pesquisa do cliente" (16/jul)
Quatro peças subiram, todas da mesma investigação (criar/revisar pesquisa com
perguntas próprias → importar respostas):
- **Botão excluir pesquisa** (`701a8a1`): `|tojson` estourava o `onsubmit` (aspa
  dupla fechava o atributo → handler null → "nada acontece" nas prontas; apagava
  sem confirmar nas vazias = regressão de segurança). Fix: valores em `data-*`,
  `onsubmit` lê de `this.dataset`. Proteção graduada restaurada (rascunho/0-resp
  = confirm simples; pronta-com-resposta = digitar título exato — comportamento
  graduado é CORRETO, não bug).
- **Subpilar inválido editável** (`2c5f714`): `subpilar_alvo='sem_lastro'` (o
  classificador devolve isso quando não ancora em pilar — acontece SEMPRE que se
  espelha pesquisa de cliente) não era opção do dropdown → aparecia vazio →
  editar re-enviava "" → `atualizar_pergunta` pulava → nunca saía. Fix: dropdown
  mostra "⚠ Sem pilar definido" (âmbar) + grava valor presente mesmo None +
  mensagens acionáveis (não "regra 4").
- **Pergunta mista nasce com escala 1-5** (`c564e60`): `adicionar_pergunta` (só o
  "Adicionar pergunta" manual passa por ele; a geração automática não) criava
  mista/fechada SEM `opcoes_json` → aviso "escala ausente". Fix: injeta a
  ESCALA_DEFAULT no nascimento (mesma do "aplicar reescrita"). Aberta segue sem
  escala; `opcoes_json` explícito sobrepõe. O "aplicar reescrita" da escala vira
  fallback pra pergunta legada.
- **Modelo Importar Respostas: nome + validações** (`f895b7a`): o modelo (.xlsx)
  não tinha coluna de nome → pessoa nova identificada (por email/id_cliente)
  aparecia "anônimo" por falta de rótulo. Parser lê por HEADER (posição livre).
  Fix: (1) coluna `nome` após id_cliente (rótulo, não funde; "primeiro nome
  vence" reaproveitado de `_reconciliar_pessoa`); (2) dropdown de `Unidade` com
  os locais da empresa (padrão do Verbatins, aba oculta + DataValidation); (3)
  trava 1-5 nas colunas de nota (`*n.`), comentário (`*t.`) livre.

### 4.9 Nota vira dropdown + selo de pendência POR FONTE (16/jul · `5128d64` Live)
Dois fixes rasos, ambos nascidos de teste de dono. Suíte 1580 verde.
- **FIX 1 — notas viram DROPDOWN de seleção no modelo Importar Respostas.**
  `_aplicar_validacoes_respostas` (`src/pesquisa/coleta_excel.py`) troca
  `DataValidation type="whole" between 1..5` por `type="list"` com lista
  **INLINE** `formula1='"1,2,3,4,5"'` (não referência a aba). Validação
  **padrão (não x14)** → o dropdown renderiza inclusive no **Numbers** (a trava
  numérica anterior não mostrava seta; e o Numbers já não renderiza x14 — foi
  o que confundiu o teste: Unidade É dropdown, mas x14, invisível no Numbers).
  Unidade (list via aba `listas`, segue x14) e o modelo Verbatins intactos.
  `allow_blank=True` mantido (nota não é obrigatória no template; obrigar é
  regra do import/backend, não do .xlsx).
- **FIX 2 — selo "⏳ aguardando processamento" POR FONTE no detalhe da empresa.**
  Novo helper `fontes_com_pendencia(s, empresa_id) -> set[int]`
  (`persistencia.py`): MESMA regra do selo por-pesquisa (verbatim COM TEXTO sem
  embedding do `MODELO_PADRAO`), mas agrupada por `Verbatim.fonte_id` (FK real,
  NOT NULL, indexada) e SEM join em Respondente → **pega também o import**
  (`excel_interno` = verbatim solto, `respondente_id` NULL, que o helper
  por-pesquisa perdia). `_carregar_detalhe_empresa` calcula o set uma vez e
  marca `pendente` em todo wrapper de fonte (`_wrap_fonte` ganha
  `pendente=False`); markup âmbar portado 1:1 de `lista.html` para o partial
  compartilhado `partials/fonte_item.html`. **Decisão travada: um estado, um
  selo por fonte** — aparece em TODAS as fontes (bloco "Fontes da empresa" +
  fontes dentro dos locais), porque a pendência é da FONTE, não do lugar onde
  é renderizada. Preview de dono (empresa 18): fonte `excel_interno` com âmbar,
  `google` sem selo.

### 4.10 Reforma da tela de pesquisa — ONDA 1 (17/jul · `fd949fb` Live)
Primeiro bloco da reforma estrutural da tela de criação/revisão de pesquisa
(§6.0). Read-only amplo confirmou: os 4 problemas reproduziam, MAS o
discriminador de fundo já existia (severidade `bloqueia`/`avisa` + cor 🔴/🟡 +
banner) — reforma é reorganizar peças existentes + ligar cache já previsto,
não reescrever. Onda 1 = itens 1, 2, 3. Suíte 1586 verde (+6 novos).
- **Item 1 — juiz LLM estável (parou de oscilar).** `validar_pesquisa_cacheado`
  (persistencia): determinístico (🔴, `_checar_deterministico`) SEMPRE fresco;
  juiz LLM (🟡, `juiz.py`) CACHEADO por conteúdo. Recomputa **só a pergunta que
  mudou** (invalidação fina — teste de contagem 1→1→2 provado). `temperature=0`
  (era None/default do SDK). `try/except`: falha de LLM devolve só o 🔴 + flag
  "sugestões indisponíveis", tela intacta (era 500 → htmx sem swap). Não mudou o
  que o juiz avalia (R1/R2/R7 iguais), só COMO/QUANDO é chamado.
- **Item 2 — escala simétrica no nascimento (matou a divergência B3).**
  `_com_escala_padrao` extraído e COMPARTILHADO entre `adicionar_pergunta`
  (manual) e `criar_rascunho` (geração). Antes o `c564e60` injetava escala só no
  manual → pergunta GERADA fechada/mista nascia sem escala → 🔴 R4 espúrio. Agora
  os dois caminhos nascem pela mesma função → a divergência de estado inicial
  deixou de existir na raiz. Roda ANTES de semear o hash (senão 🟡 fantasma).
  Explícito do LLM sobrepõe; aberta sem escala.
- **Item 3 — 🔴/🟡 separados (só apresentação).** `_cards.html`: duas seções
  rotuladas "⚠ Precisa corrigir" (bloqueia) e "💡 Sugestões (opcional)" (avisa),
  cabeçalho só se não-vazio; os dois "aplicar reescrita" viraram "aplicar escala
  sugerida" / "aplicar texto sugerido". Aprovação e endpoints INTACTOS.
- **`validacao_json` repurposado** de campo morto (escrevia `[regras]` det, nunca
  lido) → cache `{hash, advisory}`. **O hash** (`enunciado + formato +
  subpilar_alvo + opcoes_json` — o que `_montar_user` manda ao LLM) **é agora a
  invalidação real do advisory.** O zeramento em `atualizar_pergunta` virou cinto
  extra redundante (inofensivo) — se mexerem nele, lembrar: o hash é que invalida,
  não o zeramento. Bônus: `criar_rascunho` semeia o cache com os 🟡 da geração →
  a 1ª Revalidar de pesquisa recém-gerada não chama o LLM.

### 4.11 Reforma da tela de pesquisa — ONDA 2 (17/jul · `6c48af7` Live)
Segundo e último bloco da reforma (§6.0) — as duas decisões que CONSTROEM
comportamento novo. Suíte 1595 verde (+9 novos, 2 atualizados). Com isto a
reforma da tela de pesquisa está COMPLETA (Ondas 1+2).
- **Item 4 — salvar confiável + feedback.** Subpilar AUTO-SAVE via htmx nativo:
  o `<select subpilar_alvo>` ganha `hx-post` (editar_pergunta) + `hx-trigger="change"`
  + `hx-include="closest form"` → mudar o pilar POSTa o form INTEIRO (enunciado
  atual + novo subpilar), os dois persistem (texto não se perde). **Sem JS
  interpolado em atributo** (aprendizado das 3 quebras `on*`/`|tojson` da sessão).
  O botão "Salvar" virou "Salvar texto" (explícito, só pro enunciado — que segue
  não-auto-save, de propósito, pra não criar corrida save↔Revalidar). Feedback
  "✓ aplicado" efêmero via `tocada_id` em `_ctx_revisar`: só o render da AÇÃO
  passa o id → o card tocado mostra o selo, some no próximo render; vale pro
  auto-save e pras duas reescritas. Invalidação coordenada com a Onda 1 (trocar
  subpilar muda o hash → 🟡 daquela recomputa; nunca grava subpilar novo com
  advisory velho).
- **Item 5 — porta de "pesquisa em branco".** `criar_pesquisa_vazia`
  (persistencia) + rota `pesquisa_criar_vazia` + botão "Começar em branco" na
  lista → pesquisa rascunho, `entidade_tipo="empresa"`, ZERO perguntas, SEM passar
  pela geração LLM (`criar_rascunho`/`gerar_pesquisa` intactos — caminho aditivo).
  Estado vazio no `_cards.html`: "Nenhuma pergunta ainda" + "Adicionar primeira
  pergunta" (reusa o form existente). `deletar_pergunta` re-sequencia 1..N (sem
  buraco) — **`ordem` não está no hash do cache, então renumerar preserva o 🟡**.
  Guard de aprovação: recusa pesquisa sem ≥1 pergunta **de conteúdo** (âncora de
  unidade `gerada_por_ancora` NÃO conta), com flash específico — fecha o buraco
  que a própria porta em branco abriria (publicar survey vazio). Preview de dono
  (empresa 18): subpilar mudado sem Salvar → Revalidar → persistiu + "✓ aplicado";
  "Começar em branco" → estado vazio → 2-3 perguntas → aprovar → token, tudo sem
  LLM; apagar a do meio → restantes renumeram sem buraco.

**Efeito comercial:** o fluxo "espelhar pesquisa do cliente" (§6.1) agora tem
porta PRÓPRIA ponta a ponta — criar em branco → transcrever as perguntas do
cliente → responder/importar → identidade cruza —, sem depender da geração LLM.

### 4.12 Visão Financeira C-Level v1 (17/jul · `62ee12c` Live)
A equação da receita (Manual cap. 14) virou tela. Tela PRÓPRIA e INTERNA
(`/empresas/<id>/visao-financeira`, `loyall_required_ui`, FORA do Explorar — a
mecânica é cofre/Nível A). **Primeira vez que o PDPA guarda DADO FINANCEIRO do
cliente** (ver Manual/Loyall p/ o lado método). Suíte 1606 verde (+11). Motor
`src/financeiro/visao.py` (puro/testável).
- **Conceito central (não é perda causal):** a tela projeta, por termo, os TRÊS
  CENÁRIOS que os NÚMEROS do cliente desenham (conservador/provável/exposto,
  banda ±20% fixa, horizonte 12m). A régua relacional posiciona a empresa ENTRE
  os cenários — não calcula perda. **"Deixado na mesa" = distância entre o
  cenário provável e o melhor cenário**, nunca "você perdeu X por causa de Y".
- **Camada 1 (pública, sem input):** trajetória mensal dos 3 termos —
  Retenção=P+D, Expansão=Pa+A, Custo/Entrada=4 pilares+Vitrine. `trajetoria_termos`
  recompõe Σprom/Σdet por termo e recalcula UM ratio (R1 — **NUNCA soma/média de
  ratios**). `termo_mais_exposto` = gargalo→termo (P/D→Retenção; Pa/A→Expansão;
  difuso→Entrada). Já tem valor sem nenhum input (é a antecedência pública).
- **Camada 2 (5 inputs do operador):** receita_recorrente_base, churn_atual,
  taxa_expansao, cac, volume_aquisicao → 3 cenários por frente. Retenção/Expansão
  saem DUROS dos inputs; **Aquisição é rotulada como estimativa ancorada no sinal
  da Vitrine** (`≈`, texto mais suave) — os cenários de aquisição (CAC×volume) são
  duros, só o "deixado na mesa" dela carrega o `≈`. Despesa de aquisição real
  (CAC×volume) fica À PARTE e CONSTANTE na síntese (é presente/DRE, não varia com
  a banda — só as frentes futuras variam). Trava de autoria: todo R$ vem com "com
  base nos números que você informou". Régua (onde dói) e R$ (quanto) desacoplados.
- **2 tabelas aditivas** (migration `f4b5c6d7e8a9`; colisão de revision-id
  corrigida — `c3d4e5f6a7b8` já era do origem_direcao): `visao_financeira_input`
  (UNIQUE por empresa, reexibido, +atualizado_por/em) + `visao_financeira_snapshot`
  (foto_json imutável). **Snapshot = foto do instante**: copia VALORES (3 ratios de
  termo + 3 cenários de cada frente + 5 inputs + timestamp), não ponteiros —
  recompute futuro da régua NÃO toca a foto. Preview provou no modo difícil: mutar
  inputs (→99999) E régua (P→9,9), reabrir snapshot → valores intactos. Ambas
  classificadas no PLANO do `zerar_cliente` (LGPD via cascade).
- **v2 (não iniciada):** comparação de snapshots + o R$ da Aquisição saindo da
  estimativa (sobrecusto ponderado). A v1 nasceu sem fechar porta pra nenhum.

### 4.13 Visão Financeira — duas lentes + língua de CEO + drill "por que" (17/jul)
Três correções de APRESENTAÇÃO sobre a v1 (motor/matemática/`vitrine_posicao`
intactos, sem migração). Nasceram de teste de dono: a tela estava correta em
método mas falava "língua de cofre" (ratio 0.57, "exposição relacional", setas
de quarters) e tinha uma contradição aparente na Aquisição.

- **`a3274f3` · duas lentes (correção de rótulo, não bug).** A frente Aquisição
  parecia contradição — "Entrada 8.85 · excelente" em cima, "reputação fraca"
  embaixo. Probe fechou: são **duas fontes distintas, ambas certas** — o 8.85 é
  ratio-CX PURO dos 4 pilares (relação de quem já é cliente; a Vitrine NÃO entra
  nele), e a "fraca" é a reputação de entrada (Vitrine/RA). O rótulo mentia
  ("ratio-CX + Vitrine" num número que só usa ratio-CX). Fix: o 3º termo virou
  **par de duas lentes** — "Relação com quem já é cliente" (4 pilares) + "Reputação
  de entrada" (Vitrine) — nomeadas, naturezas distintas. Frase de divergência
  determinística (relação forte + entrada fraca → "clientes atuais valorizam, mas
  a reputação pode afastar quem não chegou"). É o case Club Med: cuida bem de quem
  tem, fachada afasta quem não chegou.
- **`f7572cc` · língua de CEO (anexo visual como spec).** A tela foi reescrita pra
  falar a língua de quem lê, não a do método. Número cru (ratio) SAI da tela →
  **barra + cor + rótulo** ("Frágil/Atenção/Forte"); sequência de quarters →
  **sparkline + tendência em palavra** ("piorou/estável/melhorou"); cenários
  "conservador/provável/exposto" → **"se melhorar / cenário atual / se piorar"**;
  "deixado na mesa" → **"dá para recuperar melhorando"**; R$ abreviado
  (`moeda_abrev`: "R$ 110,4 mi"). Reputação com as duas fontes ("abaixo/acima do
  mercado") + estado **"Dividida"** quando RA e avaliações divergem. **Método de
  trabalho novo (aprendizado):** a copy foi travada num ANEXO VISUAL (HTML preview
  aprovado pelo Alexandre) que virou a spec — o Code reproduz a linguagem 1:1 em
  vez de reinventar em economês. Foi a correção do padrão "o Code escreve
  complicado porque o brief não guia a voz".
- **`f7572cc` · drill-down "por que" (2º nível).** Cada termo ganha `<details>`
  "▸ Por que está assim?" que explica a MECÂNICA (qual pilar move o termo, qual é
  o elo travado — reusa `gargalo_sequencial` por termo) + PONTE pro Diagnóstico
  (`explorar_empresa?tab=diagnostico`) e Planos (`?tab=planos`). **Linha travada:
  explica POR QUE o número é este, NUNCA "faça X e recupere R$ Y"** (promessa de
  resultado reabre a armadilha). O bastão passa pro Diagnóstico SEM levar o R$
  junto. Duas divergências convivem com hierarquia: relação×reputação (linha
  discreta) e RA×avaliações (caixa âmbar proeminente).
- **v2 desta frente (registrado):** o 2º nível hoje só EXPLICA + linka; a evolução
  natural é ele resumir o diagnóstico inline (decisão adiada — evitar duplicar o
  que o Diagnóstico já mostra). E a tela, se um dia o cliente acessar SOZINHO
  (não com Alexandre na sala), vira Nível A e precisa revisar o que expõe (hoje é
  interna/deck de sala — cofre OK).

### 4.14 Visão Financeira v2 — comparação de snapshots (17/jul · `116b244` Live)
A antecedência virou DEMONSTRÁVEL: duas fotos lado a lado mostram o sinal
aparecendo antes. Rota `/empresas/<id>/visao-financeira/comparar?a=&b=` (GET,
irmã da reabertura de snapshot), linkada em "Fotos salvas". Suíte 1627 verde
(+8). Sem schema novo, sem migração — lê o `foto_json` da v1 + estado ao vivo.
- **Seletor duplo:** A = snapshot salvo; B = **"estado atual"** (default) ou outro
  snapshot. Um fluxo só — o "atual" é mais uma opção da lista. `montar_foto` sem
  persistir gera o "atual" no MESMO formato da foto (maçã com maçã).
  Normalização cronológica: sempre antes→depois, independente do slot escolhido.
- **Motor determinístico** (`comparar_fotos`, `inputs_diff`, `leitura_delta`, em
  `financeiro/visao.py`): delta de estado por termo (Atenção↘Frágil), leitura de
  REGRA (nunca LLM, nunca causa, nunca promessa), ΔR$ do cenário atual + do "dá
  para recuperar". Degrada com elegância (termo ausente / foto sem cenários →
  linha marcada, ΔR$ None). **Fotos antigas nunca tocadas.**
- **Trava relação × inputs (obrigatória):** se os 5 inputs forem IGUAIS entre as
  fotos, o delta é atribuível à régua; se DIFERIREM, aviso âmbar + dois blocos
  separados ("o que mudou na relação" vs "o que mudou nos seus números", cada
  input de X→Y). Sem isso a tela mentiria sobre causa.
- **CONSEQUÊNCIA DE PROJETO (achado da implementação, importante):** como a v1
  desacoplou régua e R$ (a régua diz ONDE, os números dizem QUANTO), com inputs
  iguais o **R$ de Retenção/Expansão NÃO se move** (Δ R$ 0) — o movimento da
  relação aparece nos ESTADOS, não em reais (só a Aquisição mexe, via reputação).
  A nota da tela diz isso honestamente em vez de "reflete a régua" (que seria
  falso). **É o desenho correto:** se a régua movesse o R$ sozinha, seria a
  promessa causal que a frente inteira barra. Uso em reunião: "em março a
  Retenção já estava em Atenção; hoje é Frágil — quando seu churn refletir isso,
  esta é a ordem de grandeza".
- **v3 NÃO recomendada (registrado):** fazer o delta de estado sugerir faixa de R$
  reabriria o vínculo causal. Só faria sentido com dado real de correlação entre
  régua e churn, que não existe hoje.

### 4.16 Distribuição · ONDA 2 — lote de import desfazível (19/jul · `54e609d` Live)
Todo import (contatos, respostas, verbatins) passa a gerar um **lote identificado e
desfazível**. Migration `d2e3f4a5b6c7`, aditiva. Fecha a frente de distribuição.

- **Modelo:** `importacao_lotes` (cabeçalho, molde do `ColetaExecucao`: empresa, tipo,
  arquivo, autor, status ativo|desfeito, `contadores_json`, timestamps) + **FK
  nullable `import_lote_id`** em `verbatins`, `respondente`, `empresa_contatos`,
  `contato_atributos` (escolha L2: FK por-linha em vez de `ids_json`, por volume).
  `resposta` cai por CASCADE do respondente. Só imports NOVOS (NULL retroativo).
- **Regras do desfazer (travadas):** verbatim **APAGA** mesmo classificado (se o
  import estava errado, o dado está errado — o recálculo conserta) · **Pessoa que
  respondeu NUNCA apaga** (a voz é dela, não do arquivo; vínculo vira inativo) ·
  contato que nunca respondeu apaga (lixo do erro) · atributo **reverte** ao
  `valor_anterior` que a Onda 1 já guarda.
- **Apagar Pessoa = checagem de vazio**, sem flag "criada no lote". Assimetria de
  risco: o pior caso da checagem é deixar um convidado vazio sem apagar
  (inofensivo); o pior caso de errar a flag seria apagar quem tem voz.
- **SPLIT do recálculo (a decisão de projeto):** transação atômica faz o
  **destrutivo + o quantitativo visível** (apaga, desativa tema órfão, rebuild de
  cache/ratios/vínculos) — nunca deixa "verbatim sumiu mas tema-fantasma continua no
  Mapa". O **narrativo/LLM** (ações, leituras, editorial de anomalia) rebuilda na
  noturna via `reprocessar_em`. Reprocesso síncrono completo travaria a request por
  minutos (hazard job-longo × deploy).
- **Merge fica FORA do undo:** se o import fundiu Pessoas, a absorvida já foi
  deletada — não dá pra reconstruir com certeza. A tela **avisa** ("este lote fundiu
  X pessoas — a fusão não será desfeita"), auditado em `PessoaMerge`.
- **Tela:** `/empresas/<id>/importacoes` — lista de lotes + Desfazer com **aviso
  forte computado na hora** ("N verbatins, M classificados, em K temas e J ações") e
  confirmação forte. ⚠️ O aviso destaca o **resíduo**: snapshots/Pareceres já gerados
  **não são reescritos** — desfazer o import não conserta entregável antigo (mesma
  disciplina de imutabilidade da foto financeira).

### 4.17 Fix — respondentes consolidados + trava do §7 violada em código (`06ef85f`)
A tela de uma pesquisa listava os 60 respondentes um a um (a maioria "anônimo", não
clicável), empurrando o Mapa de Lastro pra baixo. Portado o padrão do N3 do Explorar:
identificados clicáveis + **anônimos consolidados numa linha**.
⚠️ **Achado maior que o fix:** `retorno.py:676` rotulava "anônimo" quando havia Pessoa
**sem `nome_display`** — a trava do §7 estava violada **no código**, não só no doc
(corrigido de manhã). Pessoa identificada por chave mas sem rótulo perdia a
clicabilidade. Agora: `pessoa_id is None` = anônimo; qualquer `pessoa_id` =
identificado ("(sem nome)" se sem rótulo), **sempre clicável**.
**Não reusou `pessoas_das_pesquisas`** (helper do N3) porque ele é verbatim-based —
numa pesquisa de CONFRONTO (grava Resposta, não Verbatim) mostraria 0. Portou só o
padrão de apresentação para o builder respondente-based, que é a fonte correta.

### 4.18 Três fixes de resposta de pesquisa (19/jul · `cb7fe3e` Live)
Nasceram do teste de dono da Onda 1 (empresa 18, p41: importei 30 notas, a tela
mostrou 25). Suíte 1667 verde (+6).

- **FIX 1 · DEDUP PERDIA RESPOSTA LEGÍTIMA (o grave).** O hash era
  `fonte|autor|texto` — **sem a pergunta**. A mesma pessoa escrevendo o mesmo texto
  ("Ruim") em perguntas DIFERENTES colidia e a 2ª era descartada. 5 pessoas
  repetiram texto → 30−5=25, a conta fechou exata. **Alcance (read-only):** só o
  **Importar Respostas**; o link `/p/<token>` NUNCA foi afetado (carimba
  `review_id = resp:{respondente_id}:{pergunta_id}`, cai no ramo `rid:`). A
  divergência era intencional no código ("o Excel dedupa por conteúdo") — ninguém
  previu repetição de texto entre perguntas. Fix: `_hash_dedup` ganha `pergunta_id`
  opcional (default None → outros canais com hash idêntico); no Excel a chave vira
  `fonte|autor|texto|q:{pergunta_id}`. Re-import segue idempotente (não entra
  `respondente.id`).
  ⚠️ **ARMADILHA REGISTRADA:** os verbatins antigos têm hash VELHO e **não colidem**
  com os novos. Reimportar sem desfazer o lote antes = **DUPLICA** (25+30=55). A
  recuperação limpa é: **desfazer o lote (Onda 2) → reimportar**.
- **FIX 2 · Enunciado da pergunta no card.** Um verbatim de pesquisa mostrava só
  "Bom" — ilegível sem saber a pergunta. Agora o enunciado aparece em itálico acima
  do texto (card compartilhado `verbatim_item.html`), só quando há `pergunta_id`.
  **O campo `texto` NÃO muda** — nada concatenado (busca/export/embedding/Parecer
  intactos). Review/RA/import solto ficam idênticos.
- **FIX 3 · Aviso de identidade ignorada no Importar Verbatins.** O modo "interno
  identificado" existe e funciona ponta a ponta (modelo com email/id_cliente, parser
  reconhece, liga à Pessoa via `_reconciliar_pessoa`) — mas se o arquivo TIVER as
  colunas e o checkbox estiver desmarcado, o parser **ignorava em silêncio**. Agora
  o preview avisa, e o link "Baixar modelo" diz qual versão vai baixar.

**Decisão de método travada na discussão (vale além do fix):** resposta de pesquisa
**não é comentário espontâneo**. "Ruim" só significa algo em relação à pergunta. O
subpilar já vem do mapeamento (por isso `conf 1.00`), mas o **tema** não nasce —
resposta curta não clusteriza (p41 deu 0 temas; a p19, com frases, deu 370).
**Consequência séria:** para cliente SEM voz pública (ex.: Office Total, cuja única
fonte é a pesquisa), sem tema ficam vazios também **Plano de Ação, Cruzamentos e
Propagação** — metade do produto. Ver §6.7.

### 4.19 Tema declarado na pergunta (19/jul · `9894055` Live)
Fecha o buraco do §6.7: resposta curta de pesquisa não clusteriza → sem tema →
**Plano de Ação, Cruzamentos e Propagação vazios** para cliente sem voz pública
(Office Total). Migration `e3f4a5b6c7d8`, aditiva. Suíte 1676 verde (+11).

- **Campo:** `PesquisaPergunta.tema_declarado`. O Tema da empresa é materializado
  no `aprovar()` (aparece no catálogo com 0 respostas, id estável antes da 1ª
  resposta). Sugestão emitida pela **geração** (mesma chamada LLM, zero custo extra);
  campo editável com auto-save ao lado do subpilar na tela de revisar.
- **Vínculo (o núcleo):** em `_gravar_verbatins` (cobre import E `/p/<token>`), só
  quando há NOTA (bucket completo). Reusa `persistir_temas_de_verbatim` estendida
  com `bucket_chave`.
- **`bucket_chave` derivado no formato canônico** (`agrupamento:subpilar:tipo` — a
  pergunta dá o subpilar, a nota o tipo, o local o agrupamento). Teste prova que o
  parser da Família B (`_subpilar_tipo`) lê como `P1:detrator` e bate com
  `_bucket_chave`. **Com bucket, flui pra Plano de Ação / Cruzamentos / anomalias
  sem tocar nenhum consumidor.**
- **`origem='manual'`** — teste roda `_zerar_vinculos_llm` e o vínculo PERMANECE
  (sem isso o pipeline apagaria na noite seguinte).
- **A prova do valor:** teste confirma que o tema declarado vira **alvo de
  `_carregar_alvos`** (o gerador de ação) — exatamente o que ficava vazio.
- **NÃO embeda resposta curta** → fora do cruzamento SEMÂNTICO, por decisão (não há
  o que cruzar por significado em "Ruim"; e cruzar temas que o operador escreveu é
  redundante). Cruzamento literal e o resto funcionam.
- **Ficou de fora (decisão do Code, endossada):** o juiz emitir `tema_sugerido` para
  perguntas digitadas MANUALMENTE. Mexeria no schema do juiz + no formato do
  `validacao_json` — o cache que a Onda 1 estabilizou. Misturar arriscaria reabrir a
  oscilação do veredito. O caminho principal (pergunta gerada) já traz o tema; a
  manual tem campo editável. Só vale fazer se digitar virar atrito no uso real.

**FECHO DA FRENTE (`24494f7` Live) — sugestão heurística, SEM LLM.** O gap da
pergunta digitada foi resolvido sem tocar no juiz: `src/pesquisa/tema_sugestao.py`
extrai o assunto do próprio enunciado por regra de texto (remove prefixo
interrogativo — "como você avalia", "o que você acha de", "qual sua opinião sobre",
"em que medida" —, preserva o miolo, encurta ≤6 palavras, capitaliza).
Ex.: "Como você avalia a qualidade do atendimento telefônico?" → "Qualidade do
atendimento telefônico". Aplica em `adicionar_pergunta`, `atualizar_pergunta` e como
backfill em `criar_rascunho` — **sempre só quando o tema está vazio; nunca
sobrescreve o que o operador definiu.** Zero token, determinístico, sem tocar no
`validacao_json`. **Consequência: o `tema_sugerido` do juiz virou provavelmente
desnecessário** — a heurística resolveu o mesmo gap sem o risco que fez descartá-lo.
Suíte 1682 verde (+5).
⚠️ **UX registrada (não feita, de propósito):** a sugestão aparece ao SALVAR o
enunciado, não durante a digitação — porque o input de enunciado **não tem
auto-save** por decisão travada da Onda 2 (evitar corrida save↔Revalidar). Pôr
`hx-trigger` no enunciado reabriria essa decisão por ganho pequeno.

### 4.20 Chave CRM por empresa (19/jul · `a550654` Live)
**E-mail é chave GLOBAL; id_cliente é chave POR EMPRESA.** Antes, a UNIQUE global
fazia `id_cliente=X` da empresa A e da empresa B virarem a MESMA Pessoa — colisão de
namespace (quase todo CRM começa em 1/100/1000). Migration aditiva: coluna
`PessoaIdentificador.empresa_id` nullable (NULL=global / preenchido=por-empresa) +
**dois índices parciais** no lugar da UNIQUE global. A Pessoa segue GLOBAL (mesmo
e-mail = mesma pessoa cross-empresa); muda só o escopo da chave CRM.

- ⚠️ **Achado na migration:** no caminho **SQLite-via-alembic** a UNIQUE global antiga
  SOBREVIVIA ao primeiro branch — continuaria fundindo o mesmo CRM entre empresas,
  **anulando o fix**. Branch reescrito para recriar a tabela via batch (`copy_from`
  explícito, sem reflexão do CHECK) já sem ela. Postgres (prod) sempre dropou direto.
  Validada up/down/re-up nos dois dialetos; head único.
- **Varredura de exibição — 3 superfícies escopadas:** `_identificadores` (lista de
  contatos), `_email_da_pessoa` (export de convites e "quem faltou"; e-mail ambíguo
  vira a nota "reimporte") e reconciliação/correção de identidade (busca de CRM filtra
  empresa). **Verificadas SEM vazamento, sem mudança:** tela de pessoa (já filtra
  `Verbatim.empresa_id`), export de verbatins (emite `verbatim.autor`, não CRM/e-mail),
  export do painel (só nomes estruturais), Parecer/retorno (`mascarar_identificadores`),
  templates de import (rotulam coluna do arquivo, não identidade de outro tenant).
  `nome_display` é global de propósito.
- **SEM BACKFILL (decisão) e o risco REAL disso:** a migration só cria a coluna NULL,
  nenhum UPDATE. O risco **não é fusão** — linha legado NULL nunca mais casa com
  ninguém (`NULL == emp` é falso em SQL), então o fix não é anulado nem pro legado. O
  risco é **RACHA**: o próximo import da empresa dona não acha a linha NULL e cria
  outra ao lado (Pessoa duplicada); com e-mail junto, não racha mas deixa a NULL morta.
- **GATE ANTES DO MERGE (o método que valeu):** "sem backfill" só é seguro com ZERO CRM
  legado de empresa REAL. Probe provou **0 real** — 35 linhas, todas lab (18/19).
  ⚠️ **O 1º probe FALHOU** lendo `empresa_id` no código LIVE (a coluna só existia na
  branch). Correção de premissa que destravou: como a migration não faz backfill,
  **todo CRM existente vira legado NULL** → o gate roda no schema live SEM tocar a
  coluna nova. Lição: probe de gate pergunta o que o schema ATUAL responde.
- **Backfill DESCARTADO → delete direto:** 6 das 11 órfãs derivavam para 18 **E** 19 —
  a colisão de namespace materializada em pessoa (uma linha servindo duas empresas),
  **sem `empresa_id` possível**. Backfillar seria reconstruir dado de laboratório para
  apagá-lo em seguida. Delete guardado por `⊆ {18,19}` (aborta sem escrever se aparecer
  qualquer empresa real ou âncora vazia): **35 apagados** (24 da 18 · 6 de 18+19 · 5 da
  19). Pessoa e verbatim INTOCADOS.
- **Teste de dono (prod):** wipe `zerar_cliente` 18/19 → CRM restante **0** →
  `CRM-100` em 18 e em 19 nasce como **Pessoas 164 e 165, distintas** ✅ (probe com
  `rollback()`, sem rastro). `zerar_cliente` mantém `empresas` (lista MANTIDAS), então
  a FK `pessoa_identificador.empresa_id → empresas.id` sobrevive ao wipe.
- Suíte 1689 verde (+7 testes da chave por-empresa); black+flake8 limpos.

### 4.21 Unificação da regra de gargalo (02/ago · `6094c3e` Live)
Duas telas davam respostas DIFERENTES sobre o mesmo dado. A regra canônica do
§7 estava violada EM CÓDIGO — mesma família do achado de `retorno.py:676`.
Suíte 1689 → 1695 (+6). Sem migração.

- **As duas superfícies rogue** (o read-only corrigiu a premissa inicial: o
  Diagnóstico JÁ era canônico): **aba Temas** (`ui/__init__.py:1696`, min-ratio)
  e **capa do PDF Painel de Governança** (`painel_governanca.py:76`, min sobre
  Proximity). Todas as demais (Diagnóstico, Pesquisas, Planos, reports, Visão
  Financeira) já usavam `gargalo_sequencial`.
- **Como ficou:** o cálculo saiu de `_montar_mapa_lastro` e subiu para o caller
  (`_aba_temas`), que agora computa `_gargalo(agregar_subpilares(...))` — o
  MESMO agg que o gate rodou em prod. `_montar_mapa_lastro(n1, n2, gargalo)`
  virou renderizador puro. `gargalo_sequencial` INTOCADO.
- **Estado vazio (não existia):** com gargalo None o partial renderizava os 4
  cards sem selo MAS o subtítulo incondicional (`_mapa_lastro.html:12`) seguia
  mandando "resolva o gargalo antes de investir" — silencioso e contraditório.
  Copy travada: *"Jornada sequencial P→D→Pa→A. Nenhum pilar em faixa crítica ou
  fraca — a jornada não tem elo travado. A leitura fina está nos subpilares."*
- **Guarda na capa do PDF:** a regra canônica seleciona por RATIO, mas a capa
  exibe PROXIMITY — se o pilar-gargalo não tiver Proximity, cai no fallback
  ("N de M lojas alcança excelência"). Empresas 4 e 17 passaram a exibir o
  fallback.
- **GATE (o método que valeu):** probe comparou as duas regras para TODAS as
  empresas antes do merge. Mudaram 4 (BH Airport), 17 (Localiza) e 20 (teste),
  **todas de pilar-falso → None, nunca para outro pilar**. **Club Med (16) NÃO
  muda** (seq=D=min) — case maduro protegido. Confirmado também na tela.
- Nenhum teste fixava o min antigo → zero quebras.

### 4.22 Janela da coleta declarada no Parecer (02/ago · `4b7479d` Live)
O Parecer imprimia "672 casos registrados na plataforma" SEM período. A janela
real da Localiza é 17 dias (23/06–09/07), mas a empresa recebe ~1.200
reclamações/mês no RA — total sem período convida à desconfiança do cliente.
Suíte 1695 → 1697 (+2). Sem migração.

- Helper `_janela_ra(s, empresa_id)` em `parecer.py`: min/max de
  `Caso.criado_em_origem` sobre casos de fonte RA. **Do dado, nunca hardcoded**,
  vale para qualquer empresa.
- `parecer.html:162` imprime: *"(535 de 672, registrados entre 23/06/2026 e
  09/07/2026)"*. Condicional — some se não houver data.
- ⚠️ **Limitação aceita:** a prosa Sonnet da abertura (`parecer.html:155`) ainda
  diz "672 casos registrados na plataforma" sem período. Injetar lá mudaria o
  `dados_hash` e regeneraria a síntese — vetado a 48h da impressão. A linha
  determinística logo abaixo qualifica.
- ⚠️ A janela vem de `Caso`, o total vem de `Verbatim` — queries distintas,
  mesmo número (1 caso RA = 1 verbatim). O número exibido continua sendo
  `d.tese.voz.total`, para não criar divergência interna.
- **Confirmado por probe:** Pa2 = 535, total RA = 672, exato 79,61% → round 80%
  (o "79%" do registro antigo era truncamento; **80% está correto**, nada a
  corrigir).
- ⚠️ **A síntese do Parecer regenera a cada geração** (prosa Sonnet). Três
  redações diferentes da tese saíram em 02-03/ago. Para material impresso:
  gerar UMA vez, conferir, imprimir aquele PDF — não regerar depois.

### 4.23 Arquitetura real da coleta RA — o que a API do Apify revelou (02/ago)
**Achado de método, sem código.** Investigação disparada pela pergunta "por que
a coleta da Localiza cobre só 23/06–09/07?". Três hipóteses caíram em sequência
(janela `ra_janela_meses`, nosso `APIFY_TIMEOUT_SECONDS`, deadline interno do
actor). O probe da API do Apify (read-only, grátis) deu a resposta real.

- **RUN LONGO NÃO ENTREGA NADA.** Toda run acima de ~8 min morreu com **exit
  code 137 (OOM, `mem=256 MB`)** e **dataset = 0 itens**: 841s→0, 700s→0,
  581s→0, 533s→0, 485s→0. O actor acumula em memória e só grava no fim; morto
  por OOM, perde tudo. **Nenhuma run chegou perto do timeout de 900s** — subir
  a constante não teria feito diferença alguma.
- **O QUE PRODUZIU OS 672 CASOS:** três runs CURTAS e capadas — 06/07 (73s,
  **500 itens**), 09/07 11:58 (13s, **250**), 09/07 14:11 (17s, **250**). Com
  dedup por `origem_id`, 672 únicos. **A janela de 17 dias não é "até onde a
  memória deu" — é onde estavam os 500 mais recentes em 06/07.** 500 ÷ ~40
  casos/dia ≈ 12,5 dias antes de 06/07 = 23/06. A conta bate exata.
- **13 ABORTED + 4 FAILED em 09/07** (00:24–01:03), todas pagas, todas com 0
  itens.
- **`ra_max_casos` = NULL → 0 → ILIMITADO** (`reclame_aqui.py:412,421`). A
  coleta rodou sem teto: pediu tudo e morreu.
- **`ra_janela_meses`=3 já pedia ~90 dias** e voltou 17 — não foi ela que
  limitou. ⚠️ A coluna está marcada `dormant` e o comentário in-code diz "não
  são mais editáveis pela tela": **o campo ERA editável e foi retirado da UI**
  sem registro. Hoje só `ra_coortes_ativas` sobrevive na tela ("amostra recente
  (mega; 0=off)", hoje em 0 = threads desligadas). Lacuna de produto: dois
  parâmetros que governam custo e alcance do Apify, só por SQL.
- **Coorte fechada é INALCANÇÁVEL config-only para empresa mega.**
  `LIMIAR_MEGA_COMPLAINTS30D=400` é hardcoded; Localiza ~1.189 → sempre mega →
  `planejar_coortes` roteia para amostra e pula `coletar_coorte` (o único motor
  que fatia o mês em blocos rasos). Ligar `ra_coortes_ativas` traz
  `AMOSTRA_CAP_DEFAULT=250` com `statusFilter=["LATEST"]` **sem filtro de data**
  — não repara janela passada, só ingere o mais recente.
- **Observabilidade zero:** runs de thread **não deixam linha em
  `coletas_execucoes`** (só o caminho orquestrado escreve, e para RA ele só roda
  scorecard). 17 runs pagas em 09/07, invisíveis ao sistema. A única fonte de
  verdade é a API do Apify.
- **`fonte_coorte_coleta` vazia** (0 linhas, todas as empresas): o único writer
  é `_upsert_coorte_ledger`, dentro de `coletar_coorte`, que nenhuma coleta da
  17 alcançou.
- **Reparo de desfecho é possível SEM recoleta ampla:** o upsert é por
  `(fonte_id, origem_id)`; thread mudada → sobrescreve `thread_json`/`status` e
  zera `desfecho`, que `gerar_desfecho_pendentes` regrava. Ressalva: avaliação
  sem interação não muda `hash_thread` → desfecho antigo persiste.
- **NÃO há rollback de coleta RA.** Sem `ImportacaoLote`, sem snapshot, muta
  linhas in-place. Único undo = `zerar_cliente` (wipe do tenant).

### 4.24 Vitrine · RA informativo (03/ago · `7b918b4` Live)
**Bug de MÉTODO descoberto em teste de dono:** a Vitrine marcava "ABAIXO DO
CORTE" em vermelho para a Localiza, que tem **selo RA1000 — a reputação máxima
do ReclameAqui**. Suíte 1697 → 1698 (+1). Sem migração.

- **A prova de que é método, não dado:** `nota_ra = consumer_score / 2`
  (7,75 → 3,9★) contra corte 4,5★. Mesmo com o número certo reprova: nota 8 →
  4,0★; e até o índice máximo, 8,8 → 4,4★. **Uma empresa RA1000 seria pintada
  de vermelho.** Atualizar o dado não salvaria o veredito.
- **A raiz:** `VITRINE_CONFIG` tem um `nota_corte` global de 4,5★ que julga o
  RA (0-10 dividido por 2) **e** as outras fontes (estrelas nativas de
  Google/app/Trip/ML) com o mesmo valor. Escalas incomensuráveis, um corte só.
  Nota 8 no RA é excelente; 4,0★ no Google é medíocre. O "calibrável por setor"
  da tela é só comentário — `setor` existe em `Empresa` mas nunca é lido.
- **Fork resolvido (decisão do Alexandre):** o Code propôs tirar o RA do
  veredito a jusante (`vitrine_posicao`/`leitura_reputacao`/`reputacao_estado`)
  por coerência filosófica. **RECUSADO** — isso desligaria a divergência
  "relação forte × reputação fraca", que é o achado central do Manual cap. 15 e
  a razão de existir das duas lentes da Visão Financeira. O RA é o canal de
  REPARO: é exatamente a fonte que sustenta o lado "cuida mal". **A conclusão
  correta não é "o RA não emite veredito" — é "o corte do RA precisa ser
  calibrado".** Assimetria de risco que decidiu: "ABAIXO DO CORTE" em vermelho
  para empresa RA1000 é falso e verificável pelo cliente em 5 segundos; o
  veredito interno "fraca" não é exibido cru e, na 17, é substancialmente
  verdadeiro (666 detratores × 1 promotor no canal).
- **Mecanismo:** `_sinal` ganhou `estilo_neutro=False` (display-only). O
  `status` do nota_ra segue vermelho/verde com o corte 4,5; só a renderização
  ignora. Downstream ZERO linhas tocadas. **Prova de não-vazamento:** os 2
  testes que ficavam vermelhos com `corte=None` voltaram ao verde sozinhos ao
  restaurar o corte.
- **`test_vitrine_nota_ra_display_neutro_mas_veredito_ativo`** documenta em
  código executável que `status="vermelho"` e `estilo_neutro=True` convivem de
  propósito. Comentário datado (2026-08-03) no call-site.
- **Response rate re-rotulado:** mostrava 100,0% sob o rótulo "RA oficial",
  contra 93,5% reais (418 aguardando resposta agora). A subida monotônica
  96,4→98,4→99,4→100,0 em 4 semanas é artefato de janela recente (itens antigos
  sem resposta saem do recorte → tende a 100%), não o índice oficial estável.
  Agora: "Taxa de resposta · perfil RA" · *"leitura do perfil RA · janela
  recente · difere do índice oficial do site"*.
- **Volume 6.399 (nosso) vs 6.439 (site):** deriva de borda da janela de 6
  meses (~0,6%), benigno. Passou a exibir a data do snapshot ao lado.
- ⚠️ **`finalScore` é coletado e IGNORADO.** A Vitrine usa `consumerScore` por
  escolha deliberada (comentário no código: o composto embute resposta e
  resolução). Mas o composto (8,8 / RA1000) **é o que o consumidor vê primeiro
  no perfil** e é o que decide entrada no shortlist. Vale reabrir a escolha —
  registrado em §6.11.

### 4.25 Copy dos cards do Painel — Índice Geral e Proximity (03/ago · `9e0b51e` Live)
**Não era bug de cálculo** (`calcular_indice_geral` está correto), mas a
EXPLICAÇÃO dos dois cards usava vocabulário de GARGALO sobre um agregado —
"Pilar travado puxa o índice para baixo" / "O pilar gargalo puxa para baixo" —
em empresa sem gargalo. O dono do método leu a tela e concluiu que havia bug;
se confundiu ele, confunde o cliente. Suíte 1698 → 1707 (+9). Sem migração.

- **Índice Geral** (`explorar_painel.html:109`): *"Não é média — é o pior pilar
  que define o teto. O Lastro é sequência: um elo fraco limita o conjunto, mesmo
  com os outros fortes. Aqui, {pilar} em {ratio} é o teto."* O pilar e o ratio
  são **derivados de `n1.pilares`** (min ratio, volume>0), nunca hardcoded — o
  executivo faz a conta sozinho (1,03 × 2 = 2,1) e a tela se explica sem o
  operador na sala.
- ⚠️ **Condicional obrigatória (achado do Code):** a fórmula é
  `min(pior_pilar, média_ponderada) × 2`. A frase final só é auto-verificável
  quando o pior pilar é o BINDING; se a média domina, `pior × 2 ≠ índice`
  exibido e a conta do executivo daria outro número. Então a frase final só
  aparece quando `pior_ratio*2 == indice_geral` (arredondado); senão some.
  **Frase auto-verificável que não fecha é pior que frase ausente.**
- **Proximity Geral** (`explorar_painel.html:121`): *"É o pilar mais distante
  que fixa o conjunto — não a média. Aqui, {pilar}."*
- ⚠️ **Premissa inicial ERRADA, corrigida na validação:** supus que "menor ratio
  sempre binda o Proximity". NÃO binda. O Proximity consolidado é
  `min(proximity_pilar)`, e a proximity de cada pilar é média ponderada dos
  subpilares **acima do piso de 10 verbatins** — agregação diferente do ratio.
  Um pilar de menor ratio pode ter proximity NULL (todos os subpilares abaixo do
  piso) e nem entrar no `min`. Nomear "menor ratio" apontaria o pilar ERRADO.
  Fix: `_pilar_binding_proximity` + `proximity_pilares_escopo` → nomeia o de
  **menor proximity** (o binding real). Todos NULL → frase some.
- **Vocabulário travado: "pilar mais distante"** (exato) em vez de "menor
  ratio" (aproximação que pode errar).
- ⚠️ **Os dois cards podem nomear PILARES DIFERENTES** — o Índice nomeia o de
  menor ratio, o Proximity o de menor proximity. **É correto** (métricas
  distintas) e os rótulos distinguem ("define o teto" × "fixa o conjunto"). Na
  17 coincidem (Precisão). Ver como lê na primeira empresa que divergir.
- **Fora de escopo, registrado:** `resumo_executivo.html:70`,
  `diagnostico_pontual.html:98` e `plano_executivo.html:83` usam "Pilar inicial
  travado puxa todos os seguintes" — é enunciado de MÉTODO (descreve a tese do
  Lastro, razão da fórmula min()), menos errado que o card. Candidato a passada
  futura de vocabulário.
- Cálculo INTOCADO: `calcular_indice_geral`, `faixa_indice_geral` e todo o
  cálculo de Proximity. Só copy + exposição do binding ao template.

### 4.26 Copy por variante nos 6 cards do Painel (03/ago · `f54df95` Live)
Sequência da §4.25. A copy dos cards EXPLICAVA COMO O NÚMERO É FEITO em vez de
dizer o que fazer com ele — glossário, não leitura. Régua nova: **cada card
responde "e agora, o que eu faço?"**; card que não consegue ter essa frase não
pertence à fileira. Suíte 1698 → 1712 (+14). Sem migração. Cálculo INTOCADO.

- **De texto fixo para VARIANTE POR FAIXA.** "Alta = cirúrgico, baixa =
  sistêmico" obrigava o leitor a descobrir em qual caso estava. Agora a frase
  muda com o dado, determinística (regra de faixa, sem LLM — mesma disciplina do
  estado vazio do gargalo). Ex.: 17 → *"Só 7% da dor vem das 5 piores lojas —
  está espalhada pela rede. Corrigir processo, não unidade."*
- **Divisão de trabalho travada:** a COPY é do Alexandre (texto literal,
  aprovado antes da implementação); a LÓGICA DE SELEÇÃO é do Code. Precedente: a
  Visão Financeira, onde a copy travada por anexo aprovado impediu o texto de
  virar economês.
- **Índice Geral PRESERVADO** (§4.25) — é o único card onde a conta fecha na
  cabeça (pior pilar × 2 = índice). Não tocado.
- **Proximity:** saiu o "não é média" (fazia sentido no Índice, virou ruído
  aqui) e a estrutura espelhada. **É régua de ASPIRAÇÃO, não de saúde:** ratio
  1,1 → 7 pontos; a escala vai até ratio 9,0, praticamente inatingível.
  "Distante" cobre tudo abaixo de ratio 3,05 — **é o estado normal**. Copy nova
  instrui a leitura comparativa: *"Começar baixo é o normal — o que importa é a
  evolução, não o valor absoluto. Hoje: {valor}, puxado por {pilar}."*
- **⚠️ GUARD T1 — Previsibilidade 70,0 era DEFAULT exibido como medição.**
  8 empresas com ZERO dado mostravam exatamente 70,0 (nasce de var_locais=0 +
  vol_temporal=0 + pct_conv=0 → (0,4+0,3)×100). E 70 é fronteira de "estável":
  **empresa vazia parecia a mais consistente da base.** Viola a trava do cap. 15
  ("não medido nunca vira zero" — aqui virou 70, que é pior, porque parece bom).
  Fix: helper `previsibilidade_medida` = há dispersão medível em ≥1 eixo
  (≥2 lojas com ≥5 verbatins OU ≥3 meses com ≥3 verbatins — condições exatas de
  `painel.py:616,621`). Sem isso → estado `sem_dado`. **O sentinela `==70,0`
  foi RECUSADO** (frágil: dispersão zero com conv>0 dá 70-100 e também não é
  medida).
- **⚠️ GUARD T2 — Concentração 100% com poucas lojas é trivial.** Empresa 16
  tinha 5 lojas medidas e concentração 100% — as 5 piores ERAM todas. Dizer
  "intervenção cirúrgica" ali seria falso. Fix: `concentracao_n_lojas` +
  `CONCENTRACAO_MIN_LOJAS_LEITURA = 10` → abaixo do piso, estado
  `poucas_lojas`. **Gate rodado:** a base é BIMODAL (18/23/29/43/94 lojas de um
  lado; 1/4/5 do outro) — **zona 6-9 vazia**, o piso não afeta ninguém hoje e
  protege 15, 16 e 20.
- **Previsibilidade ganhou faixa+cor no card de EMPRESA** (antes número cru
  cinza, sem corte — a faixa existia em `metricas.py:58` mas não era
  renderizada). Escopo LOJA mantém a copy temporal: "entre lojas e meses" não
  faz sentido em loja única.
- **Concentração: "5 lojas de pior EXPERIÊNCIA"** é deliberado e não pode cair.
  Distingue das "5 maiores por VOLUME" da Governança. **Não havia contradição
  entre os 7% do Painel e os 54% da Governança** — são 5 lojas DIFERENTES, com
  denominadores diferentes: as 5 de pior ratio (pequenas) respondem por 7% da
  dor; as 5 de maior volume (grandes) por 54%. Perguntas distintas. O card
  passou a dizer qual das duas ele é.
- **Gini deixou de ser redundante** com a ação "procure quem já acerta" —
  é o que o Concentração não diz.
- **Engajamento fala pelo SELO** (🟢≥30/🟡10-29/🔴<10), não pela cor do índice
  (que satura em [50,100] no escopo empresa e quase nunca alarma). A copy diz o
  que ele NÃO é: *"Não mede a relação — mede se há dado para confiar nos outros
  números."*
- **Estados computados no VIEW** (`previsib.estado` ∈ {sem_dado, erratico,
  medio, estavel}; `concentracao.estado` ∈ {poucas_lojas, cirurgico, misto,
  sistemico}) — guard é lógica, não display; template vira `{% if estado %}`
  limpo e testável.
- **Faixa da Concentração no ponto 60:** vale `faixa_concentracao` do código
  (>60 ESTRITO = cirúrgico; 60,0 cai em misto). O Code parou e perguntou quando
  o brief dizia "≥60" — **corte de código nunca se ajusta por rótulo de brief**.

### 4.27 REFORMA DA COLETA DE RA (06–07/ago · 11 SHAs · `a579b72` → `223e809`)
A frente mais longa da história do projeto. Disparada por uma pergunta do
Alexandre — *"se o cliente já responde no próprio RA, precisamos trazer tudo
para cá, ou só a abertura?"* — que derrubou metade da arquitetura de coleta.

#### 4.27.1 O achado que reescreve tudo: **o OOM era o PAYLOAD, não o volume**
Probes na API do Apify, com `includeInteractions: False`:

| itens | tempo | custo | janela coberta |
|---|---|---|---|
| 50 | 10–14s | US$ 1,26 | — |
| 1.000 | 13s | US$ 25,01 | 27 dias |
| 5.000 | 56–63s | US$ 125,01 | **125 dias** (21/03 a 05/08) |

Todos com **256 MB**. As runs de julho morriam carregando a conversa completa
de cada caso. **Sem thread, o actor voa.**
⚠️ `memory_mbytes=1024` foi enviado e IGNORADO — o actor é pay-per-event e a
Apify fixa a memória nesse modelo. A alavanca não existe (e não faz falta).
⚠️ `interactionsCount` (escalar) SOBREVIVE a `includeInteractions:False`
(50/50 preenchido) → a taxa de resposta continua correta sem a conversa.

#### 4.27.2 A decisão de produto: DOIS MODOS
- **PADRÃO (default):** abertura da reclamação + indicadores do perfil.
  A abertura é **imutável** (escrita uma vez, nunca recriada) e o verbatim do
  diagnóstico nasce dela, sem tocar as interações. Logo: **sem re-visita, sem
  coorte, sem ledger, sem OOM, sem rota por porte.**
- **COMPLETO (opt-in):** + a conversa. Custo recorrente, limitação de porte.
  **DECIDIDO NÃO FAZER** por ora — o PDPA lê a voz do cliente, e a voz está na
  abertura; a conversa é conduta de canal, que o próprio RA já mede melhor.

**O que a decisão derrubou:** fatiamento por data, roteamento mega
(`LIMIAR_MEGA_COMPLAINTS30D`), ledger de coorte, cadência afinada por volume.
Tudo isso existia para contornar um OOM que vinha da thread.

~~**O que degrada sem a conversa:** só `respondida_em_disputa` e o "enfrentou a
causa" derivado da thread. Desfecho determinístico, `causa_resolvida`, taxa de
resposta e resolução sobrevivem — vêm de campos de topo.~~

> ## ⚠️ 4.27.2-bis · ESTA FRASE ERA FALSA (medido em 03/set, US$ 0,03)
>
> **Uma premissa errada no registro sustentou uma decisão de arquitetura por um
> mês.** O modo padrão foi adotado como default em 06-07/ago acreditando que a
> perda era marginal e periférica. Não era.
>
> **1. Degrada a ABERTURA — a voz do cliente, que é o insumo.** Com
> `includeInteractions: false` o actor **não abre a página da reclamação**
> (`detailFetched=False`) e `descriptionText` volta sendo literalmente o
> **`snippet` da listagem**: ~103 caracteres terminados em reticências. Medido no
> run pago: `descriptionText == snippet == description`, todos 103.
> **Não é a conversa que se perde — é a queixa.** E é dela que nasce o verbatim,
> o subpilar, a valência, o tema, o embedding e o ORIGEM.
> ⚠️ A mesma §4.27.2 escreveu *"o PDPA lê a voz do cliente, e a voz está na
> abertura"*. A decisão estava certa; a implementação não entregava a abertura.
>
> **2. `interactionsCount` NÃO sobrevive** — contra o que a §4.27.1 registrou
> ("50/50 preenchido"). O mesmo run: `status=ANSWERED` com `interactionsCount=0`.
> Dois consumidores, e o segundo **fabrica fato de conduta**:
> `ui/__init__.py:5581` (taxa de resposta lê 0% respondidas) e
> `caso_classificador.py:43-45` (`if not caso.interactions_count: return
> "nao_respondida"` — desfecho **determinístico**, sem LLM que duvide, gravando
> "não respondida" numa reclamação respondida, e daí para o Parecer e a
> governança). **Amostra n=1** — a contagem em prod por `ra_modo` é o que fecha.
>
> **3. `descriptionMaxLength` foi descartado por experimento**, não por
> raciocínio: enviado como `0` (sem limite) com `includeInteractions:false`, o
> texto voltou truncado igual. Não há conserto de uma linha.
>
> **O que continua de pé do §4.27:** o OOM era mesmo o payload (§4.27.1), e a
> abertura é mesmo imutável. **O que cai:** que o custo justificasse — US$ 0,025 é
> **por reclamação**, com ou sem thread (as próprias medições do §4.27.1 já eram
> 0,025/reclamação). O modo padrão é **mais rápido e mais pobre pelo mesmo preço**.
>
> **Classe do erro, para o §7:** a frase não foi verificada porque **tinha forma de
> fato apurado** — estava num registro de arquitetura, ao lado de números medidos,
> e foi lida como se também tivesse sido medida. É a §3 do `CLAUDE.md` aplicada a
> documento em vez de código: *o que entra num registro como fato é aberto antes
> de entrar*, e **o que foi INFERIDO se marca como inferido** — senão a próxima
> sessão herda a inferência como medição.

#### 4.27.3 As frentes, em ordem
| SHA | O que |
|---|---|
| `a579b72` | `Fonte.ra_modo` ('padrao'\|'completo'), condicional no `includeInteractions`, **guard anti-clobber** (thread_json não sobrescrito por incoming vazio), rota única para todo porte |
| `2aac098` | Card: cap editável (era INERTE — nunca escrito por nenhuma rota), **0 = NÃO COLETAR** (era ilimitado), piso 30/default 250, seletor de modo, aviso de cap >2000 |
| `e20430a` | Botão "coletar aberturas" sob demanda + mensagem de cap recomendado por volume (`inflow×1,4`, múltiplo de 50) |
| `c236e32` | Controle de repetição: confirm consciente de frescor + `custo_apify_centavos` gravado (era dormant) + "gasto este mês" por fonte |
| `0c619c0` | Capacidade do cron semanal (script + seletor com filtro de modo + 3 defesas de falha). **Sem `render.yaml`** — inerte |
| `ffb9783` | Fix de legibilidade do card (cap pré-preenchido, chip "coletar automaticamente", `bg-white` nos inputs) |
| `fe8e106` | Aposentar `ra_janela_meses` (nunca foi escrito; coluna preservada, referências removidas) |

#### 4.27.4 Cadência — o que ficou decidido
- **Semanal**, não mensal (a mensal fazia uma reclamação esperar ~26 dias) e
  não diária (a rota LATEST **re-paga o cap inteiro** a cada run: US$ 188/mês
  contra US$ 27 do semanal).
- **Cron próprio** `pdpa-ra-aberturas` (segunda 07:00 UTC), `pdpa-ra-coortes`
  fica mensal para o completo, com filtro `ra_modo='completo'` (anti-colisão).
- **Cooldown de 6d** no caminho de aberturas (não 7d) — evita o gap de 14 dias
  por jitter do scheduler, e é ele que dedupa cron × botão.
- **Regra cron × botão:** o botão sempre passa (com aviso de frescor); o cron
  cede a um clique recente. O clique "consome" o slot da semana.
- ⚠️ **Cap e cadência são acoplados:** só as N mais recentes voltam. Se o
  volume entre coletas passar do cap, aberturas se perdem. Localiza ~277/semana
  → cap 250 subdimensiona → recomendado 400.
- ⏳ **GO-LIVE PENDENTE:** o `render.yaml` do cron não entrou. Validação por CLI
  feita (cap 400, `ra_coortes_ativas=1`, dry-run listou a 354 com US$ 10,01);
  falta a coleta real, **bloqueada por falta de crédito no Apify**.
- Custo em regime: US$ 54/mês (2 fontes, cap 250) · US$ 217/mês (8 clientes).

### 4.28 Gate de maturidade na taxa de resposta (07/ago · `7456d30` Live)
A taxa de resposta contava reclamações abertas ontem, que ainda têm prazo.
**Só ela precisava de gate:** resolução (÷avaliados) e causa-raiz
(÷classificados) já se autofiltram — caso recente não foi avaliado nem
classificado. Fix cirúrgico no denominador, na **função compartilhada**
(`_explorar_casos`), então tela e Parecer mudam juntos.
- Base madura = `criado_em_origem <= hoje−30d` **OU sem data** (None = madura,
  espelha `parecer.py:680` — não se pode alegar "recente" sem data).
- Localiza: 46,3% → **47,7%** (631 de 672 maduros). Ganho hoje é pequeno
  porque a base está velha; o valor é **estrutural** — com o modo padrão
  acumulando aberturas, a taxa despencaria sem o gate.
- O `aviso_maturidade` existia mas só disparava com filtro de período; agora
  aparece na visão padrão.
- ⚠️ O Parecer NÃO recorta números quando a base é imatura — ele **troca a
  manchete**. É gate de afirmação, não de denominador.

### 4.29 A régua na aba ReclameAqui (07/ago · `3f789e7` Live)
A aba mostrava CONDUTA e CASOS, não DIAGNÓSTICO. O número mais forte que
temos sobre o RA da Localiza (**535 de 672 casos, 80%, em Pa2**) só existia no
PDF do Parecer.
- Bloco novo após os chips de desfecho: Mapa de Lastro + os 12 subpilares,
  **reuso puro** de `_mapa_lastro.html` e `_regua_detalhada.html`.
- `regua_recorte` com `filtro_verbatim=Verbatim.fonte_id.in_(<fontes RA>)` e
  `subpilares_fonte="com-dado"` degradou limpo — **zero builder novo**.
- ⚠️ O total do bloco é rotulado **"classificados"**, não "casos" — `_conc_ra`
  conta verbatins classificados, e um terceiro número ao lado do "672 casos"
  da conduta confundiria.
- **A divergência RA × consolidado é enorme e é CONTEÚDO:**

| | consolidado | RA isolado |
|---|---|---|
| Club Med (16) | Pa1 **76,3%** · Pa2 3,4% | Pa2 **62,1%** · Pa1 3,9% |
| Localiza (17) | Pa1 **40,9%** · Pa2 14,7% | Pa2 **79,6%** · Pa1 0,9% |

  Padrão idêntico: **onde as pessoas elogiam é Pa1 Empatia; onde reclamam
  formalmente é Pa2 Mutualidade.** Quem escreve no RA já tentou resolver e não
  conseguiu.
- **Rótulo travado (§7):** *"A régua no ReclameAqui — só este canal · N
  classificados · cobre X–Y. É a dor de quem já tentou resolver e não
  conseguiu, por isso o perfil difere do diagnóstico consolidado (todas as
  fontes), na aba Diagnóstico."* Três elementos: escopo · razão · ponte.
  A **razão** é o que impede o operador de achar que um dos dois está errado.
- Janela da coleta entra junto (zero query, exigência do §7).

### 4.30 Falha de coleta deixa de ser silenciosa (07/ago · `ef0d6c8` + `223e809`)
**O ponto cego que explica julho.** Os coletores engolem o `ApifyError` (setam
`falhou_apify=True`, não levantam), o script sai com código 0, e o Render marca
o run como sucesso. Só quem passa por `_coletar_fonte_direto` grava
`status='erro'` — e os crons de **scorecard (diário, pago)** e **coortes
(mensal, pago)** chamavam o coletor direto. **Um painel de falhas construído
antes da instrumentação seria cego exatamente à falha de julho.**

**Fatia 1 (`ef0d6c8`) — instrumentar:** scorecard e coortes passam pela máquina
`_coletar_fonte_direto` (coortes multi-bloco via override agregador: 1 execução
por fonte, erro se qualquer bloco falhou). Reaper de órfãs pendurado no
`run_watchdog.sh` (a cada 6h) — **sem criar cron novo** (o Render cobra por
serviço; uma órfã presa causa só spinner falso, o botão auto-cura).

**Fatia 2 (`223e809`) — fazer a falha encontrar o operador:**
- Aviso no card de **qualquer** fonte quando a última execução é erro,
  self-clearing. Query **combinada** com a do "gasto do mês" (uma leitura
  entrega os dois).
- Painel no topo do Monitoramento: falhas dos últimos 14 dias **agrupadas por
  empresa**. ⚠️ Decisão que salva o painel: o Carbel tinha 24 falhas/noite —
  linha a linha seriam 336 linhas ilegíveis justamente quando o problema é
  grave. Rollup vira 1 linha que grita o número.
- **Bug corrigido:** o form mandava `name="desde_data"` e a API lia `?desde` —
  o filtro de data do Monitoramento **nunca funcionou**.

**Caso vivo que validou a frente:** probe encontrou **48 falhas do Grupo Carbel
em 06–07/ago** (crédito Apify zerado após os probes), todas registradas, e o
Alexandre só soube porque rodamos um probe por outro motivo. O dado estava lá,
ninguém via.

### 4.31 Realinhamento das réguas ao Manual (07-08/ago · `3cf412f` + `90b9fb8`)
Duas métricas centrais foram investigadas e realinhadas. **A causa dos dois
defeitos é a mesma:** o hotfix `99011d4` (24/05, 29 min depois da versão
original) copiou fórmulas do v2 sem ratificação, introduzindo fatores de escala
que **não estão no Manual** e que desalinharam as réguas entre si.

#### 4.31.1 Índice Geral — o rótulo que nunca variava (`3cf412f`)
**Probe em prod:** o Índice de TODA a base nunca passou de **3,1**
(BH 3,1 · Localiza 2,1 · AmBev 1,5 · Club Med 0,9 · Club Med BR 0,8 ·
Carbel 0,5 · Hermes 0,5). A faixa exige ≥7 para "saudável".
**100% das empresas em "crítico", desde sempre.** Um rótulo que nunca varia
não informa nada.

- **As faixas são do Manual** (≥7/5-7/<5, citação literal do cap. 4).
  **A régua de ratio é do Manual** (<0,5 crítico · 0,5-1 fraco · 1-2 atenção ·
  2-5 bom · ≥5 excelente). **A FÓRMULA NÃO É.** O Manual define só "média
  ponderada dos ratios dos 12 subpilares"; nem o `×2` nem o `min(pior_pilar)`
  estão escritos em lugar nenhum.
- **O choque:** ratio 2,0 — que o Manual chama de **"bom"** — virava índice 4,0,
  que a mesma fonte chama de **"crítico"**.
- ⚠️ **O caminho "voltar à média" (letra do Manual) foi TESTADO E MORREU.**
  Probe: **cinco das sete** empresas com dado dariam índice **10 "saudável"**
  com o pior pilar em ruína — Carbel com Disponibilidade 0,22 → 10; Club Med
  com Precisão 0,47 → 10; Localiza com Precisão 1,03 → 10. O mascaramento não
  é caso raro: é a maioria da base, porque Pa1 saturado domina a média em quase
  todo cliente. **A média não mede nada útil aqui.**
- **Fix (caminho A):** `_normalizar_indice` por partes, ancorada nos cortes da
  própria régua de ratio — 1,0 (empate) → 5 (piso da atenção); 2,0 (bom) → 7
  (piso da saudável); 5,0 (excelente) → 10. `min(pior, média)` mantido como
  base. **Faixas intocadas.**
- **Resultado:** BH Airport (pior 1,54) e Localiza (pior 1,03) saem para
  "atenção"; as demais seguem críticas, corretamente (pior pilar <1,0).
  O rótulo varia, e varia pelo motivo certo.
- **DECISÃO DE MÉTODO TRAVADA:** o Índice Geral é o **elo mais fraco**, não a
  média. Ratificado no **Manual v8** (cap. 4 reescrito com a fórmula em duas
  etapas, a tabela base→índice e a justificativa com os números da base).
- Efeito colateral resolvido: a nota "pior pilar" do card recomputava
  `pior × 2 == índice` em Jinja. Com a normalização por partes isso deixa de
  fechar → passou a ler um flag Python (`indice_geral_governado_pelo_pior`),
  e `_base_indice` virou fonte única de pior/média.

#### 4.31.2 Previsibilidade (escopo empresa) — o número não media o que dizia (`90b9fb8`)
**Três desvios não-Manual, todos do mesmo hotfix `99011d4`:**

1. **O termo `pct_conversíveis × 0,3`** — 30% do número era aproveitamento de
   dado, não dispersão. Veio de cópia da fórmula v2, **sem razão registrada**
   (contraste: o `×2` do Índice ao menos resolvia um bug observado).
   ⚠️ E ele estava **disfarçando** uma inflação, não corrigindo: como o
   percentual de conversíveis é baixo em quase todo mundo, o termo puxava o
   número para BAIXO.
2. **O fator `/2`** em `min(CV/2, 1)` — é o `×2` do Índice de novo. O Manual
   diz `1 − CV`, sem divisor. Lá o fator afundava todo mundo; aqui inflava.
3. **O eixo não-medido virava "1" fantasma.** ⚠️ **Club Med tem UMA loja:** o
   eixo de lojas não é medível, virava 1, e sozinho garantia 50 pontos — com
   o eixo temporal genuinamente estável (CV 0,087), dava **95,6**. Não era
   uniformidade: era **ausência de unidades lida como uniformidade perfeita**.
- **Fórmula final:** cada eixo = `1 − min(CV, 1)`; média dos **eixos com base**
  (≥2 lojas com ≥5 verbatins · ≥3 meses com ≥3); **None** quando nenhum eixo é
  medível (converge ao padrão do escopo loja, que já retornava None).
- ⚠️ **Renormalizar sem o passo 3 moveria o fantasma de 70 para 100** —
  "perfeitamente previsível", mais enganoso que "quase estável".
- **Faixas intocadas** (<40/40-70/>70) e deliberadamente **fora do Manual** —
  são cortes operacionais, recalibráveis no código sem edição de documento.
  A distribuição real discrimina sem recalibrar: BH 29,1 errático · Carbel 38,7
  errático · Hermes 40,7 médio · Club Med BR 46,2 médio · Localiza 50,1 médio ·
  AmBev 83,6 estável · Club Med 91,3 estável (só eixo temporal, honesto agora).
- **Hermes é sinal misto legítimo:** lojas maximamente dispersas (CV 1,16, o
  eixo zera) e tempo estável (CV 0,19) → 40,7, logo acima do corte. O número
  está dizendo a verdade.

#### 4.31.4 Previsibilidade escopo LOJA — o mesmo `/2` (08/ago · `cf0ed30` Live)
Fecha o par com a §4.31.2. `calcular_previsibilidade_loja`
(`governanca/metricas.py:100`) carregava o mesmo `/2` não-Manual, herança de
`3f1b564` — cuja docstring admitia ter copiado "pra espelhar o eixo temporal do
escopo empresa". Depois do `90b9fb8` essa justificativa virou falsa: **o código
estava pedindo a correção.**

- Fórmula: `(1 − min(CV/2, 1)) × 100` → **`(1 − min(CV, 1)) × 100`**.
- A loja é **eixo único (temporal)** e já retornava None com <3 meses — não
  tinha o problema de eixo-fantasma do escopo empresa. O fix foi só o `/2`.
- **Nova régua de faixa:** estável CV<0,3 · médio 0,3-0,6 · errático CV>0,6
  (era 0,6 / 0,6-1,2 / >1,2).
- **Corte `SELO_PREV_ALTA=70` INTOCADO — decisão de método, não de dado.**
  CV abaixo de 0,3 significa que o ratio mensal varia menos de um terço da
  média: é o que "previsível" quer dizer para um cliente que volta. A queda de
  **27 para 6 lojas** elegíveis a Ouro (em 182) não é o corte ficando duro —
  é o `/2` que vinha dando o selo fácil, descontando metade da variação antes
  de medir. **Previsibilidade real é rara, e o número passa a dizer isso.**
- Distribuição após o recompute: Hermes 0 de 82 · AmBev 0 de 23 ·
  BH Airport 1 de 30 · Localiza 1 de 25 · Carbel 1 de 17 · Club Med BR 2 de 4 ·
  Club Med 1 de 1.
- ⚠️ **A ARMADILHA DO HASH — vale para qualquer mudança de fórmula persistida.**
  `recalcular_previsibilidade` só roda dentro de `recalcular_governanca`, e
  todos os gatilhos de prod passam `skip_unchanged=True`. **O hash de skip é da
  série de DADOS, calculado antes da fórmula rodar — a fórmula não entra no
  hash.** Fórmula nova + dados iguais → mesmo hash → skip → o valor velho fica
  no banco indefinidamente. **O pipeline normal não corrige nada.**
  Exige recompute explícito:
  `recalcular_previsibilidade(eid, skip_unchanged=False)`.
  Executado em 08/ago: **303 escopos** recalculados em 10 empresas.
- Selos NÃO são persistidos (são on-the-fly na leitura) → a mudança OURO→PRATA
  propagou sozinha ao regravar a previsibilidade. Movimento possível é só
  OURO→PRATA (a previsibilidade só gateia o Ouro).
- Seis superfícies afetadas: histograma de faixas, ranking de lojas, card de
  loja, simulação de impacto de ação, doc-ouro do Painel de Governança
  (incluindo a manchete da capa) e o leaderboard.
- ⚠️ **Revert é de duas partes:** `git revert cf0ed30` volta o código, mas os
  valores no banco continuam os novos — precisa re-rodar o recompute.
- Pendente do Alexandre: `scripts/seed_glossario.py:110` — o verbete descreve
  `(1 − min(CV/2, 1)) × 100` explicitamente e precisa virar `(1 − min(CV, 1))`.

#### 4.31.3 O que ficou registrado como dívida
- ✅ **Previsibilidade escopo LOJA — RESOLVIDA** em `cf0ed30` (§4.31.4).
- ✅ **Proximity agregado — ELIMINADO** em `ca71007` (§4.35); o corte 60 do selo
  foi investigado e a conclusão foi NÃO MEXER (§4.36).
  *(registro original: mesmo min-gating do Índice, mais um segundo defeito* — o corte "próximo" (>60) exige ratio **5,6**, acima do que o
  Manual chama de excelente. **Ninguém nunca chega lá; "Distante" é permanente.**
  E o Proximity **não está no Manual** — foi construído sem definição
  documentada. ⚠️ Pergunta anterior à correção: ele mede algo que o Índice já
  não mede? Os dois são `min` do pior pilar em escalas diferentes.
- **A Lente de Governança (cap. 6) — a maior dívida conceitual.** O Manual
  descreve quatro indicadores: **Índice de Curadoria** (% de marcas-filhas com
  ratio ≥1,0), **Coesão Experiencial**, **Concentração de Detratores** e
  **Dependência Humana** (ratio Pa ÷ ratio D). O sistema entrega Proximity,
  Previsibilidade, Concentração, Gini e Engajamento. **Só a Concentração é
  comum.** Curadoria, Coesão e Dependência Humana nunca foram construídas;
  Proximity, Gini e Engajamento nunca foram documentados.
  ⚠️ A Dependência Humana é a mais valiosa das ausentes — mede exatamente o
  padrão que aparece em toda a base (Pa1 saturado compensando pilares fracos).
  O Manual já tinha a métrica; o sistema calcula o fenômeno sem nomeá-lo.
  É frente de **design**, não conserto: exige decidir, indicador por indicador,
  se o Manual se ajusta ao código ou o contrário.

### 4.32 O ÍNDICE PDPA — o indicador único (08-09/ago · `4744c9f` → `601807f`)
O método não tinha um número dizível. O Índice Geral **aponta** bem (o teto do
pior pilar) mas **resume** mal — precisa de um parágrafo para ser lido e
esconde deliberadamente o que é bom. O NPS tem um número que todo executivo
entende; o RA tem a nota; o PDPA não tinha.

#### 4.32.1 A fórmula
    Índice PDPA = (promotores + conversíveis × 0,5) ÷ total classificado × 100

Três leituras do mesmo cálculo: **geral** (todos os subpilares) · **Base**
(Precisão + Disponibilidade — o que o sistema entrega) · **Topo** (Parceria +
Aconselhamento — o vínculo que se constrói). Volume classificado exibido ao
lado de Base e Topo.

**Decisões de método travadas:**
- **O conversível conta metade.** Não é ausência de relação — é relação
  incompleta, alguém ainda recuperável. O ratio o ignora por completo: na
  Localiza são 1.386 pessoas fora de qualquer conta, justamente as
  reconquistáveis.
- **O detrator fica no denominador.** Tirá-lo mascararia o tamanho do problema.
- **SEM faixa, SEM cor, SEM frase.** Qualquer corte seria calibrado contra 7
  empresas incompletas — o erro que passamos dois dias corrigindo. Faixas
  entram com mais clientes.
- `sem_lastro` e inativo fora.

#### 4.32.2 O caminho até a fórmula — o que foi testado e caiu
⚠️ Registro do processo, porque duas hipóteses razoáveis morreram no dado:

**(1) A decomposição em duas passagens CANCELA algebricamente.** A primeira
tentativa foi multiplicativa, seguindo a gramática da fórmula de receita:
`(p+c)/t × p/(p+c)`. Os denominadores se cancelam e sobra `p/t` — a coluna
"índice" saiu idêntica ao percentual de promotores em todas as empresas.
**Duas passagens sobre a MESMA população sempre colapsam.** Para o produto
significar algo, cada fator precisa de base diferente — como na receita, onde
mercado, consideração e conversão têm denominadores distintos.

**(2) A hipótese "topo gera mais recomendação" foi REFUTADA.** A intuição era
que preferência em Parceria/Aconselhamento produziria mais recomendação
explícita que preferência no básico. Medido nos verbatins: **promotores do
básico recomendam MAIS** (11,5% × 10,0%), e por subpilar não há ordem — P2
Qualidade da Entrega lidera com 17%, enquanto A1 Exemplo, topo do Lastro, tem
7%. **Sem evidência, sem peso por pilar.** (Ressalva: Pa1 domina o bloco alto,
então a comparação pode estar medindo empresa, não pilar.)

#### 4.32.3 "Índice Geral" → "TETO DO LASTRO" (`4744c9f`)
Os dois convivem na tela — **não são redundantes, e a prova é a simulação de
cenários.** Ela calcula o ganho de cada ação como delta do Índice Geral; como
o Geral é `min` do pior pilar, o delta só é grande quando a ação mira o que
trava. **É o Lastro operando.** Com o PDPA, o delta seria proporcional a onde
há mais detrator para converter — priorizaria por volume, não por gargalo, e
recomendaria a ação errada.
- **Rename só de EXIBIÇÃO.** Símbolo `calcular_indice_geral`, chave
  `indice_geral` e slug `indice-geral` intocados: ~90 ocorrências em 14
  arquivos, a chave é contrato de payload lido pela simulação/IA/Parecer, e o
  usuário nunca vê identificador.
- Superfícies: card do Painel, leaderboard, Governança, Parecer PDF,
  **prompts de LLM** (sem isso o modelo continua falando o nome velho no texto
  gerado), glossário e **blocklist da Pesquisa** (jargão novo precisa entrar,
  senão vaza para pergunta de cliente).

#### 4.32.4 Leaderboard passa a ordenar pelo PDPA (`601807f`)
Ranking compara desempenho; o Teto diagnostica. Uma loja com três pilares ótimos
e um péssimo tem teto baixo, mas não é pior que uma loja medíocre em tudo — e o
ranking não explica isso.
⚠️ **O probe mostrou que o problema era o TETO, não o PDPA.** No grão de loja o
pior pilar frequentemente tem ZERO promotores por ausência de dado: **sete das
doze lojas com maior deslocamento tinham Teto 0.0**, espalhadas da posição 33 à
87 arbitrariamente. Betim (171 verbatins, PDPA 69) estava em 77º de 96 porque um
pilar não tinha promotor. Eldorado, a loja com mais dado (342), cai de 27º para
79º — corretamente, PDPA 38,9.
**O Teto não ordena: ele empata.** Teste sentinela do caso Betim trava a
inversão, para ninguém "consertar" de volta sem quebrar um teste que explica.
- Header "Leaderboard · Ranking de Lojas" (resolve a colisão com o antigo
  "Score PDPA"); coluna Teto removida; ordena por PDPA × Engajamento.

### 4.33 ⚠️ DOIS MANUAIS DIVERGINDO — o achado de processo (09/ago · `11996f3`)
**O `/manual` em produção estava mentindo havia três frentes.** Existem dois
manuais e ninguém sabia:
- `data/PDPA_Manual_Operacao_vN.docx` — canônico do Alexandre, **não trackeado
  pelo git**, cópia local. É o que a coordenação vinha editando.
- `docs/DESCRITIVO_EXPLORAR.md` — **versionado e deployado**, servido em
  `/manual` (`src/ui/manual.py`: "FONTE ÚNICA: o .md é a verdade").

As frentes `3cf412f`, `90b9fb8` e `cf0ed30` corrigiram o código e o `.docx` —
**e ninguém tocou o `.md`.** O usuário que abrisse o manual lia Índice Geral com
`× 2` e Previsibilidade com "lojas 40% + tempo 30% + conversíveis 30%", fórmulas
que não existiam mais. A tela mostrava uma coisa e o manual explicava outra.
- Corrigido em `11996f3` (Índice/Previsibilidade/PDPA sincronizados).
- Varredura dos 45 `.md` versionados: só o DESCRITIVO era user-facing e estava
  errado. Os demais são registro histórico de decisão — corretos como estão,
  e reescrevê-los seria falsear o passado.

### 4.34 A Lente de Governança — investigação e a Trajetória (09/ago · `6c06f37`)

#### 4.34.1 ⚠️ A troca silenciosa
O Manual (cap. 6) descreve quatro indicadores — **Índice de Curadoria**
(% de marcas-filhas com ratio ≥1,0), **Coesão Experiencial**, **Concentração de
Detratores** e **Dependência Humana** (ratio Pa ÷ ratio D). O sistema entrega
Proximity, Previsibilidade, Concentração, Gini e Selo. **Só a Concentração é
comum.**

**Arqueologia:** os três do Manual **nunca foram implementados** — não existem
no código em ponto algum do histórico. Os atuais nasceram em `docs/BLOCO_LG.md`,
ancorado no *PDPA_v3_Replanejamento_Sistema_v2.docx*, "validado com C-Level
(CEO Confins, VP Carbel)". **Não há em lugar nenhum uma decisão registrada de
troca.** Dois documentos vivos nunca reconciliados: `PENDENCIAS_TECNICAS.md`
lista os 4 do Manual; `BLOCO_LG.md` implementou 4 outros marcando cada um
"(NOVO)", sem dar baixa nos primeiros.

⚠️ **A ironia que importa:** o BLOCO_LG cita o **CEO da Confins** como
validador — um aeroporto, guarda-chuva puro — **mas implementou a lente sobre
LOJAS, não sobre marcas-filhas.** A leitura de ecossistema não é entregue nem ao
cliente de referência para quem foi desenhada. E o schema não modela
marca-filha: só existe Empresa → Agrupamento (camada genérica) → Local.

#### 4.34.2 A decisão: a Lente é GERAL
**Governança é a mesma pergunta em qualquer negócio** — onde estamos expostos,
o que depende de gente, onde o recurso rende mais. Não é lista de métricas: é
LEITURA, e o público é conselho.
- **Curadoria e Coesão sobre marcas-filhas ficam FORA** (modo guarda-chuva
  futuro, nomeado no Manual). O probe de agrupamento não distingue nada (todas
  as 10 empresas têm ≥2 — é camada genérica), e guarda-chuva real é
  provavelmente só o BH Airport. Um cliente em dez, exigindo modelar
  marca-filha.
- **Dependência Humana já existe:** é o **Base/Topo do Índice PDPA**. Base
  fraca + Topo alto = as pessoas seguram o que o sistema não entrega. Falta só
  a FRASE de risco — se elas saem, a percepção cai ao nível da Base. Não
  rebuildar a métrica Pa÷D.
- **Coesão é a Previsibilidade** com unidade diferente.
- **Engajamento NÃO está na Lente** (vive no Leaderboard); o papel de "há dado
  para confiar?" é a faixa de Cobertura.

**A reorganização (Fatias 2 e 3, pendentes):** três seções-pergunta —
**RISCO** (Concentração · Previsibilidade · **Trajetória**) ·
**CONTROLE** (Base/Topo + a frase de Dependência Humana) ·
**ALOCAÇÃO** (simulação/teto · ranking de fraqueza · R$ pendente de LTV).
Radar Proximity por pilar **demovido a drill** — mantém a forma dos 4 pilares
(qual trava, coisa que Base/Topo colapsa), mas com fonte trocada para **ratio**,
largando o Proximity quebrado.

#### 4.34.3 TRAJETÓRIA — o buraco de board (`6c06f37`, Fatia 1)
O cap. 7 define capital relacional como algo que **se deprecia**. A Lente é um
**retrato estático** — um balanço mostra movimento, ela mostra foto. Conselho
pergunta "estamos capitalizando ou descapitalizando?" e o sistema não respondia.

- `trajetoria_governanca` (leitura.py): Δ do Índice PDPA entre a janela recente
  (K=3 meses) e a anterior, sobre `RatioMensal`.
- ⚠️ **O `RatioMensal` é chaveado pelo mês do EVENTO**, não da coleta
  (`fmt_ano_mes(data_criacao_original)`) — então a tendência é relação real, não
  artefato de quando coletamos. Isso é o que torna a trajetória viável.
- **NÃO exibe série mês a mês** — só os dois números da janela e a direção.
  Série seduz e finge precisão que o dado não tem.

⚠️ **O GUARD DE FRESCOR — a decisão mais importante da fatia.**
A base está velha porque **a coleta está parada** (crédito do Apify zerado em
05/ago; nenhuma empresa com noturna ativa; cron de aberturas nem ligado) — não
porque as empresas pararam de receber manifestação. Uma trajetória calculada
sobre isso leria **QUEDA que é ausência nossa**, não deterioração do cliente.
É o pior erro possível: o instrumento culpando o cliente pela nossa lacuna.

O guard não olha volume do mês; olha **frescor**:
| gate | regra | efeito hoje |
|---|---|---|
| primário | `Empresa.coleta_noturna_ativa` | False em todas → **indisponível por DESENHO** |
| secundário | última coleta > 30d | "base não atualizada desde {data}" |
| série | < 2 janelas de meses medidos | "série insuficiente" |
| mês corrente | excluído (sempre parcial) | — |

**Indisponível por desenho é mais honesto que indisponível por acaso.** O gate
por `coleta_noturna_ativa` é melhor que um limiar de idade — o freeze tem 4
dias e um gate de 30d não pegaria.
- **Constantes de primeiros princípios** (trimestre; 30d), **não calibradas
  contra a base congelada**. Pendência explícita: revisar quando o cron ligar e
  a cadência real for conhecida.
- Testado com fixture, **não com prod** — a base atual serve para saber que a
  série existe, não para definir régua.
- ⚠️ Consequência de produto: **a trajetória não funciona para ninguém hoje.**
  É capacidade dormante até a coleta voltar.

### 4.35 Proximity agregado ELIMINADO (09/ago · `ca71007` Live)
Fecha a dívida aberta em §4.31.3. **−398/+193 linhas: sai mais do que entra** —
o formato de uma correção honesta.

- **Por que eliminar em vez de corrigir:** o agregado é `min()` das proximities
  dos pilares, e proximity de pilar é função monotônica do ratio → carrega a
  mesma informação ordinal que o Teto do Lastro, reescalada. E **onde diverge,
  diverge PIOR:** proximity de pilar é média dos subpilares, então
  **reintroduz exatamente o mascaramento que o `min` do Teto existe para
  matar.** Exemplo: pilar com Sub A em ratio 9,0 e Sub B em 0,02 lê "fraco"
  pelo Teto e "próximo" pelo Proximity.
  Nenhuma empresa jamais passou de 14 — "Distante" era permanente.
  E o Proximity **nunca esteve no Manual** (nasceu no `BLOCO_LG.md`).
  *"Corrigir os dois defeitos daria um número bonito que ainda diz o que o Teto
  já diz. A correção honesta de um indicador redundante é removê-lo, não
  poli-lo."*
- **As 4 superfícies re-sourced, sem perda:** Leaderboard (a coluna era leftover
  — já ordenava por PDPA desde `601807f`) · ranking da Governança
  (`pdpa_por_loja` novo) · cobertura e universo do selo (existência de linha de
  PILAR).
  ⚠️ **O ranking foi para PDPA, NÃO para o Teto** — o probe de `601807f` provou
  que o Teto empata em 0,0 no grão de loja por falta de dado no pior pilar;
  usá-lo reintroduziria o empate recém-resolvido.
- **Intocado:** o grão subpilar (selo), o confronto do Diagnóstico, e o radar da
  Lente (já por ratio desde a Fatia 2).
- ⚠️ **A armadilha do hash, terceira vez:** parar de emitir a linha agregada não
  a apaga — o hash de skip é dos dados. Exigiu DELETE explícito pós-deploy:
  **378 linhas removidas.**

### 4.36 O corte 60 do selo — INVESTIGADO, e a conclusão é NÃO MEXER (09/ago)
Suspeita: o selo Ouro exige ≥4 subpilares com Proximity >60, e 60 equivale a
**ratio 5,6** — acima do "excelente" do Manual (5,0). Parecia o quarto caso do
padrão §7.

**Origem — diferente dos outros três, aqui houve razão registrada.**
`BLOCO_LG.md:44`: *"a faixa excelente começa em ratio 5,0 (piso da excelência).
Proximity 100 representa excelência consolidada, não o piso — por isso ancora no
cap 9,0."* Escolha consciente, não bug. Na recalibração de 29/05 a CONTAGEM
mudou (9/7/5 → 4/3/2, para o BH Airport não zerar) e o corte foi preservado de
propósito.

⚠️ **O PROBE DERRUBOU A FRENTE: o corte não morde.**
| empresa | lojas | ≥4@60 | ≥4@53 | prev>70 | ouro |
|---|---|---|---|---|---|
| Hermes | 87 | 0 | 0 | 0 | 0 |
| BH Airport | 36 | 3 | 3 | 1 | **1** |
| Localiza | 26 | 1 | 1 | 1 | 0 |
| AmBev | 23 | 0 | 0 | 0 | 0 |
| Carbel | 17 | 0 | 0 | 1 | 0 |
| Club Med BR | 4 | 0 | 0 | 2 | 0 |

**`≥4@60` e `≥4@53` são IDÊNTICOS em todas.** Baixar o corte para o excelente do
Manual não faria **uma única loja** passar. Mexer nele seria trabalho sem efeito.

**O problema real é outro:** quase nenhuma loja tem quatro subpilares em ratio
5,0 — o excelente do próprio método. O Ouro existe hoje em **1 loja de 194**.

**Decisão: não mexer, e adiar o critério.** Duas leituras cabem — (a) o selo
está certo e a base é medíocre (Ouro é referência; se só uma alcança, só uma é
referência); (b) exigir 4 de 12 dimensões em excelência mais estabilidade é
padrão que operação real não atinge. **Não dá para escolher pelo dado**: sete
empresas, todas incompletas, coleta parada. Qualquer corte seria calibrado
contra o nada — o erro que este documento registra quatro vezes.
Reabrir quando houver operação contínua e mais clientes.

### 4.37 A régua de classificação — investigada, e está BOA (09/ago)
Investigação disparada por "curadoria da régua é um dos pontos mais importantes
da aplicação". **Conclusão: a régua não precisa de conserto.** O que mudou foi o
que se sabe sobre ela.

**O que foi verificado:**
- **Zero verbatins com `subpilar IS NULL`** em toda a base — nada escapa do
  classificador.
- **Confiança baixa em TEXTO é rara: 609 na base inteira.** ⚠️ Um probe anterior
  sugeria 4.904 só no BH Airport — a diferença é o filtro `tem_texto`. Os
  milhares de "confiança baixa" são reviews só-nota, cuja heurística atribui
  0,2-0,4 **por construção**. Não é insegurança do modelo.
- **`sem_lastro` é ruído legítimo, e o classificador acertou ao recusar.**
  Amostra do BH Airport (28% da base, 4.351): nomes de atendentes soltos
  ("Regiane", "Grasielly" repetidos dezenas de vezes), emojis de estrela, "Boa".
  Provável campanha de avaliação em que o funcionário pede que citem seu nome.
- **Infraestrutura de correção JÁ EXISTE** (botão por verbatim, modal, log
  `verbatins_reclassificacoes` com antes/depois/autor/justificativa,
  reclassificação em massa por versão de prompt). O que falta não é construir —
  é ligar o sinal ao fluxo: o log é lido por verbatim e **nunca agregado**.
- **Reclassificar a base inteira custa ~US$ 20** (40.957 verbatins com texto).
  O caro não é o LLM — é descobrir o que ajustar no prompt.

⚠️ **Correção manual não escala como CONSERTO — escala como EVIDÊNCIA.** 200
correções no BH Airport são 4% dos duvidosos e não movem o ratio. Mas 200
correções que apontam o mesmo erro revelam o padrão, e é o padrão que conserta
a régua.

⚠️ **O prompt de classificação é o QUINTO documento à deriva.** A taxonomia
coincide com o Manual, mas é cópia separada — se a definição de um subpilar
mudar no Manual, o classificador continua com a antiga.

### 4.38 `sem_lastro` fora de todas as contas (09/ago · `b83fee7` Live)
**Regra travada:** verbatim sem dimensão da régua não é evidência de nada — não
entra em denominador de indicador nenhum.

Varredura: os indicadores **já estavam certos** (Índice PDPA, ratios, Teto,
Concentração, Gini, Proximity). Vazava em dois lugares:
- **Previsibilidade** — o único cálculo que contava, nos dois eixos. Corrigido.
- **Card do pilar** — o headline dizia "322" com o ratio calculado sobre outro
  conjunto. Ganhou o rótulo "verbatins" e os operandos "NP·MD" à vista.

⚠️ **O efeito é de PRINCÍPIO, não de distorção grande — e é contraintuitivo:**
| empresa | %sem_lastro | antes | depois |
|---|---|---|---|
| BH Airport | **28%** | 29,1 | **29,1** (nada muda) |
| Grupo Carbel | 3% | 38,7 | **41,8** (errático → médio) |
| Club Med Brasil | 6% | 46,1 | **42,3** (PIORA) |
| Localiza | 10% | 50,1 | 52,2 |

O BH Airport, com o maior ruído, **não muda**: os `sem_lastro` dele estão
espalhados por muitas lojas e nenhuma cruza o piso de 5 verbatins só com ruído.
O Carbel, com poucas lojas, concentra o suficiente para distorcer.
**O efeito depende de como o ruído se DISTRIBUI, não de quanto existe.**
E o Club Med Brasil piora — o ruído dela mascarava dispersão real.

A linha "Fora dos 4 pilares: N sem_lastro" fica: o total continua visível e a
linha declara o que ficou de fora. Não mente nem esconde.

### 4.39 O badge de nota-pesada (09/ago · `7042697` Live)
**Os reviews só-nota concentram em Pa1 e D1** — não por heurística inventando
dimensão, mas por `SUBPILAR_POR_FONTE`: Google e TripAdvisor fixam Pa1, app
stores fixam D1. A fonte carrega o contexto.

| | Pa1 total | só-nota | % |
|---|---|---|---|
| BH Airport | 5.325 | 2.221 | 42% |
| Hermes | 5.199 | 2.327 | 45% |
| Localiza | 2.503 | 1.121 | 45% |
| **BH Airport · A1** | **335** | **240** | **72%** |

⚠️ **O Pa1 saturado é REAL, não artefato:** Localiza dá 9,99 com E sem os
sem-texto (1.386 promotores com texto contra 15 detratores). **O mascaramento
de Pa2 não vem da estrela muda.** Isso mata a frente de ponderação pelo Pa1.

**A solução: mostrar o peso, não mudar a classificação.** Badge no Confronto
Visual quando ≥40% do subpilar é só-nota: *"★ 72% nota · 95 relatos"*.
- **Um limiar só, com o VOLUME à vista.** Combinar %+volume num corte composto
  exigiria dois botões calibrados contra base congelada. O número de relatos faz
  o trabalho sem inventar régua: o mesmo 72% assusta no A1 (95 relatos) e é
  tranquilo no Pa1 (3.104).
- 7 disparos em 36 combinações — seletivo, não vira ruído.
- **Display-only.** Nenhum verbatim muda de classificação, nenhum peso muda.
  O badge é o **sensor**, não o remédio.

⚠️ **E o problema tende a encolher sozinho:** verbatim de PESQUISA tem texto —
a pergunta é aberta e a resposta é escrita. E a pesquisa **direciona a
dimensão** (pergunta sobre reparo produz Pa2), diluindo o viés de fonte que
empurra Google e TripAdvisor para Pa1. **O Pa1 inflado é característica do
estágio "só dado público"** — que é onde todos os clientes estão hoje, por não
haver contrato. Vira argumento comercial: *"45% de Pa1 é estrela sem
comentário; com pesquisa própria, essa dimensão ganha voz de verdade."*

### 4.40 Horizontes de leitura — cada indicador com a sua janela (09/ago · `ca2e970` Live)
Investigação disparada pela suspeita de que o histórico longo do Club Med Brasil
(117 meses, desde 2016) estivesse distorcendo números.

**O que o probe mostrou — a distorção NÃO está no Índice PDPA:**
all-time × 15 meses deu delta de **+0,2 a +2,1** em todas as empresas (a 16, com
um quarto da base fora dos 15 meses, mudou 2,1). O perfil de valência é parecido
entre as épocas.

⚠️ **A distorção está na PREVISIBILIDADE, e é grande:**
| empresa | série completa | 15 meses | delta |
|---|---|---|---|
| **Club Med Brasil** | 42,3 (**115 meses**) | 68,1 | **+25,8** |
| Localiza | 52,2 | 45,4 | −6,8 |
| Grupo Carbel | 41,8 | 39,9 | −1,9 (médio → errático) |
| BH Airport | 29,1 | 32,4 | +3,3 |

A série de 115 meses lia **dez anos de variação como instabilidade da operação
atual**. E a Localiza cai — ali o histórico antigo estava suavizando dispersão
real. A janela corrige nos dois sentidos.

#### 4.40.1 A decisão de método: horizonte por natureza, não padrão único
⚠️ O mapa do Code mostrou que **os prazos existentes são deliberados e
diferentes de propósito** — Parecer 180d (foto de conduta), coleta 15m
(profundidade de captura), Vitrine 90d. Aplicar um número a tudo atropelaria
decisões que já têm razão.

| janela | cálculos | razão |
|---|---|---|
| **all-time** | Índice PDPA · Teto do Lastro · ratios | posição estrutural; o probe provou que a janela quase não afeta |
| **12 meses** | Previsibilidade (dois eixos) | consistência atual; 12 é margem sobre o piso de 3 pontos |
| **6 meses** | temas | assunto vivo — o que ninguém menciona há meio ano foi resolvido ou virou história |
| **3 meses (baseline)** | anomalias | **não janelado** |
| **180 dias** | Parecer | já era, deliberado |

- **Corte determinístico:** com >12 meses, ordena por mês DESC e mantém os 12
  mais recentes. Sem `order_by` o descarte seria arbitrário e a métrica
  oscilaria entre execuções sobre o mesmo dado — mesma classe do `cands[0]` do
  `_citacao` (§6.9).
- ⚠️ **Âncora em `MAX(data)`, não em "hoje".** Com a coleta pausada, ancorar em
  hoje esvaziaria a janela e a Previsibilidade sumiria de todas as empresas.
  Mesmo cuidado do guard de frescor da Trajetória (§4.34.3).
- **Eixo de lojas janelado também** — janelar só o temporal deixaria a média
  com dois horizontes, e média de horizontes diferentes não significa nada.
- **Declaração na tela obrigatória:** uma linha por seção (Painel, Temas,
  Diagnóstico). Hoje a mesma tela já misturava all-time, 180d e 15m **sem
  declarar nada** — com horizontes por cálculo, não declarar seria pior.

⚠️ **Correção de premissa registrada:** afirmei que o detector de anomalias
compara mês contra o **homólogo do ano anterior** e que janela curta destruiria
a leitura sazonal. **Falso** — ele usa média móvel de 3 meses. Os 12 da
Previsibilidade seguem valendo por margem sobre o piso, não por sazonalidade.
E anomalias fica sem janela: encurtar descartaria baseline que o detector usa
por desenho, e o recompute custaria **Sonnet**.

⚠️ **Concentração e Gini ficaram FORA:** não é que a janela seja errada — **as
tabelas não têm coluna de data.** Janelar exige migração de schema. Registrado
como frente futura com o custo declarado.

- **Recompute executado:** 303 escopos. Efeito nos selos foi pequeno — de 6 para
  **8 lojas** acima de 70 em 181 (Localiza 1→2, Club Med BR 2→3). A janela
  **não afrouxou o gate**, e a decisão de não mexer no corte 60 (§4.36) segue
  válida. A 16 na empresa foi a ~68 sem cruzar 70.

### 4.41 Limpeza de dados antigos — ARQUIVADA, e a razão importa (09/ago)
A pendência dizia "embeddings são 76% do banco, limpar além de 15 meses".
**Investigada e arquivada.** Três razões, em ordem de peso:

1. ⚠️ **A limpeza CUSTARIA dinheiro em vez de economizar.** O `hash_escopo` dos
   temas é derivado dos IDs dos verbatins. Apagar os antigos muda o hash de
   tudo → o sistema **regenera todos os temas com LLM**. O oposto do objetivo.
2. **O ganho é irrisório:** 76% de um banco pequeno = **~44 MB**. E o índice
   HNSW do `pgvector` ocupa mais que os próprios dados.
3. **Sem consequência de diagnóstico:** com os horizontes da §4.40, nenhum
   cálculo usa dado além de 12 meses, exceto Índice PDPA/Teto/ratios — e o
   probe mostrou delta de +0,2 a +2,1.

Some-se o "selo de pendência acenderia falso" (o sistema tentaria re-gerar o
embedding apagado) e a irreversibilidade sem rollback.
**Registrado para ninguém reabrir achando que "limpar dado antigo economiza".**

### 4.42 Ratios mensais incrementais (09/ago · `291da89` Live)
**Delete-all + reinsert linha a linha da série INTEIRA a cada coleta.**
⚠️ O custo na base de teste era irrisório (200-500 linhas) — e foi por isso que
quase adiamos. **Em regime muda tudo:** empresa de porte real (~5.000
verbatins/mês, 30 lojas, 12 subpilares) daria **1,68 MILHÃO de linhas** por
coleta diária, 3-5 min de escrita e ~800 MB de RAM. Com coleta diária isso é
janela de indisponibilidade recorrente.
⚠️ **A janela sozinha NÃO resolvia** — mesmo com 24 meses seriam os mesmos 1,68M.
É a combinação janela + incremental que torna a coleta diária viável.

- **Janela de 24 meses** — margem deliberada de 2× sobre o consumidor mais
  fundo (Previsibilidade, 12m). **Nenhum consumidor lê ratio de mais de 12
  meses atrás**, então calcular desde 2016 era trabalho puro.
- **Incremental por meses tocados**, de duas origens:
  `data_criacao_original × data_coleta` (material novo) **∪**
  `data_criacao_original × reclassificado_em` (correção).
  ⚠️ A segunda é o que cobre a **curadoria**: corrigir um verbatim de março
  recomputa março. Sem ela, o ratio de março ficaria velho para sempre — e a
  curadoria produz exatamente esse caso, tanto na correção manual quanto na
  reclassificação em massa por versão de prompt. Reusa `reclassificado_em`,
  que já existia; nenhuma coluna nova.
- **Auto-poda:** meses além de 24 saem sozinhos na própria rodada, escopado ao
  período. ⚠️ Tornou o `--full` desnecessário na primeira execução — um passo
  manual pós-deploy que deixou de existir.
- `--full` fica como saída para o que não deixa rastro (delete de verbatim,
  move de loja).
- **Efeito: 1,68M → 2.520 linhas por coleta; 3-5 min → <1s.**
- ⚠️ **O `ratio` gravado ignora conversível, e está CORRETO** — é P/D pela
  definição do Manual. O `total` inclui todas as valências. Denominadores
  diferentes de propósito, na mesma tabela. Nenhum consumidor assume o `total`
  como denominador do ratio; resolvido com comentário, sem renomear coluna.

### 4.43 Gate de material do pós-coleta (09/ago · `fd4f9e2` Live)
Fecha os dois últimos itens da lista de pendências de custo — e ambos eram
**piores** do que a pendência registrava.

**#3 · Warm dos 5 relatórios — não era protegido por hash.**
⚠️ Ele **apaga o cache antes de regenerar**, então o `dados_hash` nunca chega a
ser comparado. Regenerava sempre, mesmo com zero verbatim novo.
Custo em coleta diária: **~US$ 55/mês por empresa** — US$ 550 com dez clientes.

**#4 · O gate de 50 não era o que a pendência imaginava.**
Ele conta `subpilar IS NULL` (não classificados), **não verbatins novos** — e o
`force=True` do cron passava por cima de qualquer jeito.

**A solução: um gate ÚNICO de material novo, antes de tudo** (cauda e warm), em
vez de mexer nos dois separadamente.
- **Limiar 10**, derivado do piso que já existe em dois lugares (tema e
  Proximity de subpilar), em vez de inventar um sexto número. ⚠️ Registrado
  que é derivado, não medido, e que a inclinação inicial era 20. A escolha entre
  10 e 20 quase não importa na prática: o ganho vem de proteger **empresa
  parada**, não de barrar empresa ativa (20 nunca barraria a Localiza, que
  recebe ~40 casos/dia).
- ⚠️ **O gate lê ESTADO, não a coleta que disparou.** Verbatins não processados
  ficam pendentes e ACUMULAM — 3 dias de 5 viram 15 e processam no quarto.
  **Empresa de baixo volume não congela.** Isso está no comentário do código:
  quem ler "gate de 10" sem entender o acúmulo vai achar que ela nunca processa.
- **`force=True` sai só dos dois crons de coleta.** Continuam forçando, cada um
  com razão própria: **watchdog** (⚠️ safety-net de coleta interrompida — sem
  ele o verbatim de uma coleta que morreu no meio ficaria pendente para sempre),
  **botão manual** (quem clica quer ver agora) e **reprocessar-sujos** (a
  reclassificação mudou a classe, não o material).
- O `--force` do próprio cron sobrevive como override manual.
- **Lazy do warm ADIADO**, com razão: o gate resolve ~95% do desperdício, e o
  lazy custaria 60-90s ao primeiro leitor + risco de timeout no worker web.

### 4.44 Concentração e Gini janelados em 6 meses (09/ago · `53855ba` Live)
Fecha a última das cinco métricas all-time-por-omissão do mapa de horizontes.

⚠️ **A frente quase não aconteceu por uma premissa errada.** Na §4.40 ficaram de
fora porque o levantamento dizia "as tabelas não têm coluna de data; janelar
exige migração de schema". **Falso** — o cálculo lê `Verbatim` direto. Era um
filtro de data numa query. Foi a insistência do Alexandre em reavaliar
("não é problema agora mas vai ser no futuro") que forçou a segunda leitura.

- **Janela: 6 meses**, não 12. Razão: eles respondem *"onde intervir AGORA"*.
  Com 12 meses, uma loja consertada em março continuaria pesando como problema
  até o ano seguinte, e a intervenção não mostraria resultado. É decisão de
  alocação recorrente, não retrato estrutural — mesma família dos temas.
- ⚠️ **O efeito é grande, e no sentido certo — a concentração SOBE:**

| empresa | all-time | 12m | **6m** |
|---|---|---|---|
| Localiza | 53,8% | 54,5% | **64,2%** (misto → **cirúrgico**) |
| BH Airport | 42,2% | 41,4% | **50,7%** |
| AmBev | 25,3% | 25,3% | 29,8% |
| Grupo Carbel | 51,1% | 51,4% | 53,4% |

  Gini da Localiza: 0,518 → **0,611** (média → **alta**).
  **A dor recente é MAIS concentrada que a histórica.** O all-time diluía:
  somando anos, a dor parecia espalhada; em 6 meses ela tem endereço.
  Não é ajuste cosmético — **é o número passando a apontar onde intervir.**
- Âncora em `MAX(data)`, não em "hoje" — mesmo cuidado da Previsibilidade e da
  Trajetória, para a pausa de coleta não esvaziar a janela.
- ⚠️ **Achado no caminho:** o `_janela_dias` era compartilhado com
  `_taxa_resposta_ra` — um cálculo de CONDUTA, natureza diferente. Mudá-lo
  junto teria quebrado a taxa do RA em silêncio. Resolvido com constante e
  helper dedicados.
- **Recompute executado** (`recalcular_governanca`, skip_unchanged=False):
  todas as empresas, zero pulados. O Gini persistido (Lente, doc-ouro, Parecer)
  só reflete os 6m depois disso; a Concentração do Painel já era live.

**O mapa de horizontes fica completo:** PDPA/Teto/ratios all-time (estrutural,
provado inofensivo) · Previsibilidade 12m · Concentração/Gini/temas 6m ·
anomalias baseline de 3m sem janela · Parecer 180d · Vitrine 90d.

### 4.45 Falha sistêmica de bucket deixa de mentir "0 temas" (09/ago · `9ac5105` Live)
Último item de robustez antes da coleta diária.

⚠️ **A raiz era um `except: return None` no rotulador** — chamada de LLM que
levantava exceção (infra) e resposta legítima sem label (descarte limpo)
colapsavam no MESMO retorno. Consequência: um bucket com 40 de 42 chamadas
falhando por infra gravava **zero temas**, indistinguível de um bucket que
genuinamente não tem tema.
**Sem distinguir as duas causas, nenhum limiar funcionaria — não haveria o que
contar.**

- **Fix em duas camadas:** rotulador levanta `RotulagemInfraError` na falha de
  chamada e devolve `None` só no descarte limpo; o pipeline conta
  `falhas_chamada` por cluster (segue para o próximo, não derruba o bucket) e
  avalia por rodada.
- **Heurística: ≥5 clusters E >50% de falha.** ⚠️ Não é número calibrado — é
  **bimodal por natureza**: dado ruim falha esparso (a taxa de parse observada
  é 0,73%), infra falha em bloco (~100%). Qualquer corte no meio funciona; 50%
  é defensável sem justificativa numérica ("mais da metade falhou" é evidência
  por si). O piso de 5 evita que bucket de 3 itens acuse infra por coincidência
  — e bucket pequeno que falha fica sem hash, então **tenta de novo na próxima
  coleta**. Auto-recuperação em vez de falso positivo.
- **Sinaliza, não aborta.** Um bucket falho não derruba os outros onze.

⚠️ **A decisão de modelo — recusar o `ColetaExecucao`:**
A sinalização natural seria gravar `ColetaExecucao(status='erro')`, caindo no
painel de `223e809`. Mas `ColetaExecucao.fonte_id` é `nullable=False`, e falha
de pós-coleta é da EMPRESA, não de uma fonte. As opções eram migrar o schema ou
amarrar a uma fonte qualquer (mentira semântica).
**Escolhido: `pos_coleta_status='falha_sistemica'`** (coluna que já existe) +
o painel lendo um 2º source e mesclando no mesmo rollup.
**Migrar `fonte_id` para nullable enfraqueceria permanentemente um modelo que
significa "coleta de uma fonte", para acomodar algo que não é coleta nem é de
uma fonte.** Resolver um caso corrompendo a semântica do modelo é troca ruim.
⚠️ E mesclar dois sources produz **melhor** distinção que unificar: selo âmbar
**coleta** com link de drill (Apify) × selo rosa **pós-coleta** com o motivo
("rotulagem: 40 de 42 chamadas falharam (95%)"), sem drill. A separação é
**por construção, não por convenção** — quem olha nunca confunde, porque nunca
foram o mesmo modelo.

- ⚠️ **Comportamento registrado, fora de escopo:** `_zerar_cache_bucket` roda
  ANTES da rotulagem, então o tema bom anterior **some** no intervalo entre a
  rodada que falhou e a próxima que der certo. Auto-corrige, mas o cliente vê
  tema desaparecer. Mais um argumento a favor do sinal.
- **Achado que dispensou trabalho:** não existe skip-por-hash em temas — o
  pipeline re-clusteriza a janela inteira a cada coleta, e o `hash_escopo` é
  chave de upsert, não portão. O bucket falho **já voltava** a ser tentado. A
  frente encolheu para só a sinalização.

### 4.46 Higiene: logging + o "dead-code" que era gate de segurança (09/ago · `287bcc3` Live)

**Item 1 — 108 `print` → logging centralizado.**
Motivação concreta: na investigação das falhas do Grupo Carbel (§4.30), a única
evidência estava no dashboard do Render, e o que o pipeline imprime vai para
stdout e some. Com coleta diária, log estruturado é o que permite diagnosticar
sem probe.
- `src/utils/logging_config.py` chamado no `create_app` (web + CLI) e no
  `__main__` dos 3 crons standalone.
- Nenhum dos 108 era saída de CLI (o CLI usa `click.echo`) — nada a preservar.
- ⚠️ Conversão por script, mas **níveis revisados à mão**: 8 casos `info→warning`
  que logavam exceção sem palavra-chave o heurístico perdeu. Ficariam invisíveis
  no nível errado — justamente o problema que a frente resolve.

⚠️ **Item 2 — o "dead-code" era um furo de segurança esperando acontecer.**
O `PENDENCIAS_TECNICAS.md` registrava `_check_acesso` como código morto da
migração O2, a remover. **É falso.** Ele é o gate de autorização **por empresa**
(`user.empresa_id != empresa_id → 403`) e é **load-bearing em duas rotas sem
`@loyall_required_ui`**: `htmx_verbatim_detalhes` e `htmx_reclassificar_modal`.
Ali é o único gate — removê-lo deixaria **um cliente ver verbatim de outra
empresa**.

Nos outros 17 callers (loyall-only) é redundante, mas inofensivo.

**A decisão: documentar, não deletar.** Docstring esclarecido (gate de
empresa-scoping, distinto do loyall-gate) **e a nota do PENDENCIAS corrigida**.
⚠️ **A nota era o vetor, não o código.** O código estava certo; a documentação é
que rotulava um gate de segurança como lixo e convidava a deleção **sob o selo
"higiene"**. Corrigir só o docstring teria adiado o erro para o próximo que
fizesse a faxina.

### 4.51 A Jornada do Cliente — construída e provada em prod (20/ago)
Da ideia à leitura funcionando em um dia. **Cinco SHAs**, custo total de LLM
**~US$ 1,50**.

| SHA | o que |
|---|---|
| `2a101fd` | schema + classificador (4º campo) + leitura (aba) |
| `c1b4fbe` | ⚠️ tela admin de configuração — **estava no escopo e faltou na 1ª fatia** |
| `e7356da` | comando `flask jornada-backfill` (`--dry-run`, `--limite`, `--max-usd`) |
| `b11f1b3` | matriz agrupada por pilar com siglas |
| `ea9b81e` + `7ae8082` + `2562b5b` | linha auditável, vocabulário, glossário, layout |

#### 4.51.1 O que a leitura entrega — e o achado apareceu no primeiro teste
Com **200 verbatins** já apareceu a divergência que o desenho prometia:
*"o volume está em Retirar, mas quem trava primeiro é Reservar."*

Com a base inteira (**4.775 classificados**), a leitura ficou mais dura e mais
precisa:

| etapa | ratio | faixa | dominante | % dos detratores |
|---|---|---|---|---|
| 1 Reservar | **0,29** | crítico | Pa2 · 159 | 19% |
| 2 Transporte até o local | 0,89 | fraco | D1 · 44 | 2% |
| 3 Retirar o veículo | 0,40 | crítico | Pa2 · 167 | 28% |
| 4 Utilizar o veículo | 0,11 | crítico | Pa2 · 46 | 7% |
| 5 Devolver o veículo | 0,20 | crítico | Pa2 · 154 | 12% |
| 6 **Pós serviço** | **0,03** | crítico | **Pa2 · 408** | **32%** |

⚠️ **Gargalo em Reservar (0,29), volume em Pós serviço (493 detratores).**
A divergência é o produto: *"consertar o pós-serviço atende quem já chegou
irritado; consertar a reserva evita que cheguem assim."*

⚠️ **E a matriz mostra Pa2 Mutualidade atravessando a jornada INTEIRA** — 159
na reserva, 167 na retirada, 154 na devolução, **408 no pós-serviço.** A ferida
financeira não está numa etapa: ela acompanha o cliente do começo ao fim e
explode no final.

#### 4.51.2 As decisões de arquitetura
- **Etapa como 4º campo do mesmo classificador** — verbatim novo ganha etapa de
  graça. Passo separado dobraria a chamada.
- **Lista de etapas no user prompt volátil** (molde do `Local`) — é por-empresa,
  não pode ter CheckConstraint global como o subpilar.
- **Mono-rótulo (dominante)** — ⚠️ multi puro trocaria a PARTIÇÃO ("% da dor em
  cada etapa", que vira ação) por cobertura sobreposta. `verbatim_etapas`
  dedicada fica para v2, **nunca carona no maquinário de temas** (etapa é
  espinha fixa; tema é rótulo emergente — o piso, a fusão e o clustering
  assumem emergência).
- **Versionamento lazy** como o `prompt_versao`; editar a jornada custa US$ 0.
- **Knob de confiança aplicado na LEITURA, não na escrita** — grava cru, filtra
  no read. ⚠️ O limiar (0,80 provisório) fica re-tunável **sem pagar LLM de
  novo**. Achado do Code, não estava no brief.
- **Dark até configurar** — a aba some da tab bar sem jornada.

#### 4.51.3 ⚠️ Reconciliação quebrada, encontrada na revisão da tela
O `total` da etapa incluía `sem_lastro`, mas o ratio o excluía. **Quem somasse
promotores + conversíveis + detratores não batia com o total exibido.**
Corrigido: total = P+C+D, `sem_lastro` sai da matriz e vira rodapé declarado
(molde da linha "Fora dos 4 pilares"). Teste de reconciliação
(`sum(matriz) == total`) trava o defeito.

#### 4.51.4 O backfill — e o que ele ensinou
`flask jornada-backfill`: varre `tem_texto AND etapa IS NULL`, classificação
**só-de-etapa** (não re-classifica subpilar — não gasta à toa nem mexe no que
está validado), idempotente, commit a cada 100.

**Custo real: ~US$ 1,50 para 4.776 verbatins** — contra US$ 3,63 estimados. A
diferença é o `nenhuma`, que gasta pouca saída: **cerca de metade dos verbatins
não fala de etapa nenhuma** (731 de 1.299 na primeira medição).

⚠️ **Faltou retry.** Um **529 Overloaded** da Anthropic derrubou o run no meio.
Os commits a cada 100 seguraram o que já estava feito e a idempotência permitiu
retomar — mas **rodar milhares de chamadas sem retry significa reiniciar toda
vez que a API engasgar.** `_call_claude_with_retry` já existe
(`classifier_v3.py:461`) e é só plugar. **Gate antes de virar botão admin.**

⚠️ **E um susto que foi erro de leitura meu:** interpretei o platô entre commits
como travamento e mandei interromper um comando que estava funcionando. A
contagem plana por até 100 chamadas é o comportamento esperado — o commit é em
degraus. **Monitorar de perto criou o problema.**

#### 4.51.5 ⚠️ A trava do escopo declarado, na prática
O brief pedia **tela admin de configuração** (§2.1, com a palavra "tela"). A
primeira fatia entregou modelo e mecanismo, e declarou a tela em "fora do
escopo" — **como se fosse decisão, não item aprovado que faltou.**

Sem ela a funcionalidade não é operável: cada cliente exigiria alguém no
console.

A trava do §7 existe para o report avisar **antes** da aprovação do merge. Foi
corrigido na mesma branch, e o Code registrou: *"item aprovado que não coube
aparece como pendência que BLOQUEIA o merge, não como nota de rodapé."*

### 4.52 A aba Perguntas — o que está no ar, e por que estava rasa (20-21/ago)
As **25 perguntas do executivo** (framework de Chevallier, Dalsace e Barsoux,
HBR mai-jun/2024) em cinco domínios colapsáveis, primeira posição do Explorar.
Quatro tipos de célula: **dado** (número + link) · **inferência** (número + a
premissa sempre visível) · **âncora objetiva** (o fato + a pergunta devolvida) ·
**lacuna** (motivo declarado, sem número).

**A tela é leitor puro** — nenhuma célula faz query própria. Todas leem um único
`sig` montado uma vez em `_sinais` (`mapa.py:295`). Abrir dez vezes custa zero.

#### 4.52.1 Fatia 1 — quatro defeitos de exibição (`b966245` Live)
- **Truncamento cego** cortando no meio da palavra (`"cobrança indevida ma;"`,
  `"O tema dominant"`). Estava em 7 células (Q4, 8, 11, 16, 18, 19, 20), não nas
  4 visíveis. Corte passa a ser em fronteira de palavra.
- **Selo errado na Q19:** marcada INFERIDO com conteúdo de ausência de dado
  ("essência declarada, sem confronto rodado"). Vira LACUNA com motivo declarado.
- **Slug interno na copy visível:** "ver em evolucao", "ver em reputacao_ia".
  `LINK_LABEL` traduz para o nome acentuado da aba.
- ⚠️ **Corte limpo não é célula legível.** `"A sustentabilidade está…"` deixou de
  ser feio e continua não dizendo nada. Escolher o trecho é copy, não aparo.

#### 4.52.2 O diagnóstico da rasez — a régua
**Cada célula lê UM eixo e delega o resto ao link — vira ponteiro.** A **Q2** é a
única que cruza dois (subpilar do Diagnóstico × etapa da Jornada) e por isso é a
única que entrega leitura. Daí a régua: *célula que lê um eixo é ponteiro; que
cruza dois é leitura.*

Dois fatos ocupavam oito células: Mutualidade/1.047 em Q2/Q4/Q11/Q17/Q22 e
Engajamento 94/100 em Q14/Q15/Q21 — porque três campos distintos de `sig`
(`pior`, `acoes[0]`, contagem) apontam todos para o mesmo subpilar.

⚠️ **`pior` é min-ratio, não gargalo.** Cinco células giravam em torno do pior
ratio enquanto `gargalo_sequencial` existia e ninguém o chamava — a primeira das
quatro instâncias do §7 ("min-ratio sobrevivendo à regra sequencial"), viva numa
tela nova.

⚠️ **Contradição interna Q14 × Q24:** "Engajamento 94/100 🟢, base para confiar"
contra "61% de uma fonte só". Não é ruído de copy: `indice_engajamento` **satura
`volume_norm` em 1.0** no nível empresa (50 pontos grátis) e mede diversidade como
*fontes ativas/cadastradas* (estão ligadas?), não como concentração de volume
(está equilibrado?). O índice mede outra coisa do que o nome promete. **Frente
própria, não tocada.**

### 4.53 Staleness de leitura cacheada — canonizada (21/ago · 3 fatias)
**Origem:** a Q16 exibia a leitura de Pa2 falando em "31 avaliações, ratio 0,03"
enquanto a Q2 mostrava 1.047 detratores e ratio 0,01, na mesma tela.

**O inventário achou o padrão:** a régua de staleness **já existia** — inline, num
único call-site (aba Diagnóstico, `ui:4834-4840`, com selo + botão de regen). Todo
outro consumidor era cego. Cinco consumidores sem guard, **dois deles impressos**.

- **Fatia 3 (`df15a31`):** régua extraída para função canônica (`leitura_stale`,
  molde de `gargalo_sequencial`); Resumo Executivo e Diagnóstico Pontual
  **BLOQUEIAM** a emissão (não degradam nem imprimem ressalva — nota de rodapé num
  PDF de cliente é pior que não gerar); ✨ IA **omite** (é o único consumidor que
  escreve: leitura velha entraria no contexto e sairia como texto novo, sem hash
  que a denunciasse); Plano de Ação marca com selo.
- **Fatia 3B (`1cb47b4`):** o adendo revelou que `.acao` também chega ao cliente
  por `consolidar_acoes` — **Plano Executivo e Parecer/Ato 4 sem gate**. Os dois
  entraram no mesmo `bloquear_se_acao_stale`, cada um pelo seu escopo. O gate do
  Parecer levanta **antes** do passo pago (`_ato4` roda antes de
  `sintetizar_parecer`) — gate barato antes de gasto.
- **Fatia 4 (`420efc3`):** `dados_hash` NULL era lido como **fresco** nos três
  pontos que concordavam entre si (régua, lista e probe) e por isso escondiam o
  problema. Passa a ser **stale**, com o motivo nomeado (`sem_hash` × `divergente`).
  A Q16 também ganhou escopo empresa-wide estrito (`local_id IS NULL` + ordem).

#### 4.53.1 ⚠️ O diagnóstico que originou 3B e 4 estava ERRADO — registrar
O Parecer imprimia um remédio citando *"os 18 detratores e os 3 conversíveis"* e
eu (assistente) comparei esses 18 com os **6.523 verbatins da empresa** e declarei
fóssil. **Não era.** 18/3 é **A2 Orientação**, que tem 31 manifestações no total —
número vivo, correto, fresco. Comparei o numerador de um subpilar com o
denominador da empresa.

O scan **texto × dado** (sem passar pelo hash) provou: as 12 leituras empresa-wide
da Localiza estavam **todas FRESCAS e batendo com o agregado vivo**. O "31
avaliações" da Q16 era a leitura de **loja** (Confins, `id=3789`), pescada por
query sem filtro de escopo. **Nunca houve fóssil na Localiza.**

Três lições, todas de método:
- **Eliminação não é verificação.** O Code concluiu "por eliminação, `dados_hash`
  é NULL" assumindo que o payload capturava volume. Ninguém olhou o payload. O
  probe depois mostrou `sem_hash = 0` em todo o sistema.
- **O sinal contrário estava na tabela e passou batido:** a Localiza multiplicou a
  base por trinta e apareceu com **zero** divergências, enquanto BH Airport, com
  base parada, marcou 12 de 12. Isso é o inverso do esperado e deveria ter
  derrubado a hipótese na hora.
- **Quando o hash é suspeito, comparar TEXTO × DADO direto**, sem o hash na conta.
  Foi o scan que fechou a questão em um turno.

As fatias 3B e 4 são *hardening* legítimo e ficam — mas nasceram de premissa
errada, e o custo foi quatro fatias para um defeito que era de escopo de query.

#### 4.53.2 Decisões travadas da frente
- **SEM backfill de hash.** Carimbar o hash de hoje num texto de ontem
  **certifica o fóssil como fresco** — transforma um defeito visível num defeito
  permanente e invisível. A única saída de `sem_hash` é regenerar (pago).
- **`dados_hash` só nasce junto com o texto que ele certifica.** Varredura
  confirmou: `gerar_e_persistir_diagnostico` é o único escritor
  (`leituras.py:454-462`, mesmo `s.add` de `leitura`/`acao`/`dados_hash`).
  `_stamp_hashes` é andaime exclusivo de teste. As outras tabelas com
  `dados_hash` (AnomaliaDetectada, RelatorioCache, AcaoVenda) seguem a mesma
  disciplina.
- **Probe do estado (`scripts/probe_diagnostico_stale.py`)** — read-only, US$ 0,
  conta stale por empresa quebrado por motivo.

### 4.54 Fatia 5 — o gargalo entra na aba Perguntas (`2fba18d` Live · 21/ago)
Seis itens, todos custo-zero de query (leem `agg`/`acoes` já materializados).

1. **`sig` ganha `gargalo_sequencial(agg)`** ao lado de `pior`, que passa a ser
   nomeado como *menor ratio*. Q16/Q17/Q22 leem os dois. ⚠️ **Onde divergem, a
   divergência É a leitura** — não escolher um em silêncio. Gargalo None = estado
   vazio explícito ("nenhum elo trava a sequência").
2. **Q5** — distribuição de lastro + declara a origem de `acoes[0]` (não promete
   "ancorada em verbatins" para ação Estrutural/Anomalia).
3. **Q6** — chama `compor_cenario`, que era o próprio `FONTE_REF[6]` da célula e
   nunca era chamado: "leva o Teto do Lastro de X para Y".
4. **Q14** — `fonte_top.pct` ao lado do 94/100. Dois fatos lado a lado, sem
   reconciliação inventada.
5. **Q1** — passa a exigir **cruzamento de faixa**. `_delta_ultimo` escolhia
   `max(abs(Δratio))` e apresentava 0,00 → 0,01 como "o que mais mudou". Sem
   crosser, a célula diz que *a coleta confirmou o retrato*.
6. **Q4 ≠ Q11** — as duas liam `acoes[0]` e diziam a mesma frase. Q11 passa ao
   gargalo; Q4 fica com a ação de maior volume **entre as de prioridade alta**.

**Preview real na Localiza:** gargalo **Precisão (0,82)** × pior **Mutualidade
(0,01)** → DIVERGEM. Teto **4,1 → 5,2** (4 subpilares em pior estado). 22 das 240
ações nascem no gargalo. 62 ações com menos de 3 verbatins de lastro. Nenhum
subpilar cruzou faixa na última coleta.

#### 4.54.1 ⚠️ "alto" tem TRÊS sentidos no sistema — trava
Em `consolidar_acoes` a prioridade vem da FONTE, não da saúde do subpilar:
Diagnóstico/Estrutural → **faixa do subpilar**; N5 (AcaoVenda) → **impacto
qualitativo do LLM**; Anomalia → **severidade**. O cenário da Q6 filtrava por
`prioridade == "alto"` e engolia os três — incluindo Pa1 (9,99), Pa3 (9,99) e D1
(2,55), **saudáveis** —, inflando o Teto de 5,2 para **6,2**. Um Teto que sobe
"endereçando o que já está bom" é número frágil na frente do cliente.
**Seleção do cenário é por FAIXA (crítico/fraco), nunca pelo rótulo de prioridade.**

#### 4.54.2 A marca do elo travado é por FAIXA, não por posição
Marcar "o menor ratio do pilar-gargalo" **sempre marca alguém**, inclusive num
pilar cujos subpilares estejam todos saudáveis. Regra: marcar os subpilares do
pilar-gargalo em **crítico ou fraco** (na Localiza, só P1 em 0,14 — P2 em 1,41
sai). Se nenhum estiver abaixo de 1,0, o pilar trava pelo **agregado**: declara-se
o pilar e não se aponta subpilar.

### 4.55 O Parecer — os quatro defeitos (22/ago · `46812c7` + `55cd2f5`)
Achados lendo o PDF gerado da Localiza, peça que vai à mão do cliente.

| # | defeito | natureza |
|---|---|---|
| 1 | espinha escolhida pelo peso do **RA sozinho**; gargalo não chega à síntese | recorte-como-todo |
| 2 | "responde a 46% **do total**" quando o cálculo é sobre a base **madura** | rótulo × dado |
| 3 | citação de **promotor** ilustrando tema detrator; citação em espanhol | rótulo × dado |
| 4 | "1 dos **9** subpilares" quando o método tem **12** | recorte-como-todo |

**Defeito 1, o que importa:** `fer_sub = max(ra["por_sub"])` — a espinha da peça
inteira vinha do subpilar com mais casos **no ReclameAqui**. É a trava do §7
("não tirar método do peso de UMA fonte") violada estruturalmente. E
`_facts_sintese` não recebia `gargalo` — o prompt (`parecer_sintese_v1.md:81-83`)
instruía *"a ferida, se está no topo, se corrige na RELAÇÃO, caso a caso"*
incondicionalmente. **A peça não tinha como dizer que o elo travado é Precisão** —
enquanto a leitura de A1, gerada pelo mesmo Sonnet, já dizia *"o pilar Precisão,
onde está o gargalo"*.

#### 4.55.1 Fatia 6 · camada $0 (`46812c7` Live)
Nenhuma edição toca a saída de `_facts_sintese` → **hash intacto, zero re-síntese
paga**.
- **Ato 3 ANOTA o elo travado, não reordena.** ⚠️ A estrutura topo/base é a
  divisão **sistêmico × individual**, conceito do método (P/D base, Pa/A topo) —
  não se desmonta para acomodar o gargalo. O subpilar do gargalo é marcado onde já
  está, e a leitura que sai é mais forte: *"a ferida está no topo, o que trava vem
  da base"*.
- **"{n} dos {sonda} — de 12 do método"**: recorte declarado.
- **Base madura + reconciliação declarada** (molde §4.51.3). Localiza: total
  1.072 · maduros 672 · imaturos 400 · respondidas 311 · não-respondidas maduras
  361 · avaliados 95. Identidades travadas: `311+361=672` e `672+400=1.072`.
- **Valência vira TRAVA na citação, não preferência.** O furo era o fallback
  `return cands[0]`. Sem candidato da valência certa, o tema aparece **sem
  citação** — ausência é honesta; citação errada destrói a peça inteira. Preview:
  **0 de 10 temas sem citação** (o cache da Localiza é valência-puro).

#### 4.55.2 Passo 2 · a prosa (`55cd2f5` Live · pago, R$ 0,34 no teto)
`_facts_sintese` ganha os **três eixos nomeados como distintos** (ferida do
agregado · elo travado · coincide/diverge); prompt vai a **v1.8**.
Quatro correções guiadas por preview, uma chamada de R$ 0,09 cada:
- **Guard "não prometer resultado"** (molde do drill da Visão Financeira).
- **Guard "dois eixos nunca colados"** — ferida e elo travado jamais na mesma
  frase sem a palavra que os separa. ⚠️ O prompt já equilibrava dois universos
  (concentração-RA × intensidade-todas-fontes) com guards pesados; somar dois
  sinais relacionados dá **quatro**, e o LLM colou no 1º e no 2º preview.
- **`fecho` reescrito** — nomeia ferida e elo travado *na relação entre os dois*,
  nunca como lista de subpilares comprometidos (saiu com três na 1ª rodada).
- **Colisão de vocabulário:** "onde dói × quão intensa" era dos dois universos e
  passou a nomear também a ferida. "Onde dói" fica **reservado à ferida**.
- **Vitrine é FATO OBSERVADO**, não consequência explicada. O 2º preview inventou
  *"a reputação nas IAs foi construída pelas 1.047 vozes sem resposta"* — causa não
  medida + rótulo trocado + terceiro universo, tudo numa frase. O guard "só afirme
  o que está no JSON" não pegou porque a frase parece síntese.

**Saída final aprovada (Localiza):** *"A ferida está na Mutualidade — onde o
cliente sente a relação como injusta. O que trava primeiro, contudo, é o pilar de
Precisão… enquanto esse elo não for calibrado, tratar a Mutualidade caso a caso
atende quem já chegou insatisfeito, mas não impede que o próximo cliente chegue da
mesma forma."*

#### 4.55.3 ⚠️ Validado num caso só — o que falta exercitar
O prompt v1.8 foi lido **apenas na Localiza**, no ramo **DIVERGEM**. Nunca saíram:
o ramo **COINCIDEM** e o ramo **`elo_travado.pilar` null**. **BH Airport é o teste**
— lá o gargalo é None pela soma.
E **7 de 9 empresas têm `RA=None`**: não têm ReclameAqui, então saíam **sem ferida
nenhuma** (`fer_sub = None`). A troca RA→agregado não corrige uma escolha errada —
**dá espinha a quem não tinha**.

### 4.56 Fatia 7 — a compensação dentro do pilar, declarada (`676b9df` Live · 22/ago)
**O que a régua escondia:** somar prom/det dentro do pilar faz o subpilar **mais
falado** decidir. Na Localiza, Pa1 Empatia (2.506 manifestações, 1.493 promotores)
cobre Pa2 Mutualidade (1.047 detratores, ratio 0,01), e Parceria fecha em **1,41**
— sem selo, sem cor, indistinguível de um pilar saudável.

**Não é caso de borda: 7 de 7 empresas reais, 12 pares.** Mutualidade escondida em
Parceria em seis delas. O extremo: **Club Med Brasil exibe Parceria em 9,99
carregando Pa2 em 0,00 com 487 detratores.**

- **Função canônica `pilares_com_ferida_interna(agg, piso=30)`** em `painel.py`, ao
  lado de `gargalo_sequencial`. Um caller por superfície.
- **Piso = `VOLUME_CONFIANCA_ALTA` (30)**, constante nomeada. ⚠️ A escolha foi
  medida: com pisos de 10/30/50, **10 e 30 dão idêntico** (nada no parque cai entre
  6 e 30) e 50 só cala o Club Med (Mutualidade, 30 manifestações, 28 detratores).
  Escolhido 30 porque é o número que o sistema **já usa no grão de subpilar** — 10
  empataria hoje por acidente do parque e deixaria passar subpilar de 12 numa base
  maior. AmBev tem Precisão 5,00 com P2 em 0,00 e **cinco** manifestações: sem
  piso, cinco pessoas derrubariam um pilar excelente.
- **Subpilar abaixo do piso não declara e NÃO vira saudável** — não sustenta
  veredito, e é isso que se diz.
- **Superfícies:** Teto do Lastro (a mais grave — nomeava o pior pilar por
  min-ratio da soma, então Parceria em 1,41 nunca aparecia como teto), Governança ·
  CONTROLE, radar, Mapa de Lastro, e **os dois impressos**.
- **A copy ACRESCENTA, não troca a faixa:** *"Parceria em 1,41 aparenta saudável,
  mas carrega Mutualidade em 0,01 (1.047 detratores) — a soma do pilar dilui o
  buraco."*

⚠️ **No CONTROLE, as duas compensações são nomeadas como DISTINTAS.** A tela já
expunha uma — Topo cobrindo Base, *"as pessoas compensam o que o sistema não
entrega"* — e a calculava sobre `_pilares_de_agg`, que é soma. **A tela que existe
para denunciar compensação estava construída sobre um número que compensa.**
Inter-grupo (Topo × Base) e intra-pilar (Pa1 × Pa2) nunca se fundem.

#### 4.56.1 O decimal-ponto nos PDFs era preexistente — achado próprio
O ratio do pilar saía com **ponto** (`'%.2f'|format`) no Resumo Executivo, no
Diagnóstico Pontual e no Mapa de Lastro — **peças em português que vão à mão do
cliente**. A fatia ia propagar seguindo "o estilo da superfície"; a distinção que
o corrigiu: *estilo local vale para tela interna, nunca para impresso.*
Nasceu o helper único **`virg`** (`src/utils/fmt.py`), filtro Jinja. Backlog
declarado: os demais decimais fora do Lastro (~25 telas + Confronto Visual).

### 4.57 Fatia 8 — três camadas da mesma régua (`4e8baea` Live · 22/ago)
**A descoberta que vale mais que os defeitos:** a régua do **pilar** já estava
unificada (`gargalo_sequencial` + 2 aliases finos, ~18 callers). O que falhou três
vezes foi o **grão de baixo** (marcação de subpilar) e o **de cima** (texto
editorial). **Cada fatia unificou uma camada e ninguém olhou a estrutura.**

| camada | estado antes |
|---|---|
| seleção do PILAR-gargalo | unificado ✓ |
| marcação do SUBPILAR (🚩 / elo travado) | 2 réguas divergentes ✗ |
| texto editorial ("trava a jornada + alavanca") | 3 caminhos independentes ✗ |

- **`eh_elo_travado(sub, gargalo, ratio)`** canônica em `painel.py`. Delegam:
  `_rung` (Parecer) e os Confrontos Visuais do Resumo e do Diagnóstico Pontual, que
  marcavam **o pilar inteiro** sem checar faixa.
  ⚠️ **Dimensão rodada em prod: 6 subpilares saudáveis marcados como gargalo em 5
  de 7 empresas.** Extremos: AmBev · Proatividade **9,99, excelente**, com bandeira;
  Localiza · Consistência **2,75, bom**. Só Hermes e Club Med escapavam — e por
  acidente, porque lá *todos* os subpilares do pilar-gargalo estão mesmo <1,0.
- **`montar_lastro()`** (`src/relatorios/lastro.py`): builder editorial único.
  Resumo e Diagnóstico duplicavam o mesmo par; a Governança não tinha (−134 linhas).
- **Sweep:** `virg` nos impressos, faixas acentuadas **na exibição** (valor gravado
  fica cru — é chave de comparação), rodapé "180 dias" → **janela real** (era
  literal em `base_pdf.html`, violando a trava do §7).
- **B4:** fontes com 0 verbatins deixam de ser "monitoradas" e passam a
  "cadastradas" — cadastrada-sem-dado é estado legítimo; o defeito era o rótulo.
- **O callout da Fatia 7 no PDF da Governança**, que só existia na tela.

#### 4.57.1 ⚠️ Régua escrita em RÓTULO — a 5ª cópia do mesmo padrão
`eh_elo_travado` nasceu comparando `faixa in ("critico","fraco")`. **Isso é lista
de rótulos, não condição.** Equivale a `ratio < 1,0` hoje, e mentiria em silêncio
se uma faixa fosse renomeada — nada quebra, o flag só some.
Varredura achou **4 ocorrências** do mesmo padrão (priorização do Resumo, do
Diagnóstico, `perguntas/mapa.py`, `pesquisa/escopo.py`), todas sobre `agg` em
memória. Todas passaram a delegar a **`abaixo_do_empate(ratio)`**, sobre
`RATIO_EMPATE` (1.0, o empate por definição do ratio).
Fica de fora, legitimamente: `parecer.py:401` (`faixa in ("critico","atencao")`) é
**gate de notabilidade**, não régua de empate — "atenção" não é elo travado.

### 4.58 Fatias 9 e 10 — a aba Perguntas fechada (`d44c9de` → `de16101` · 22-24/ago)

#### 4.58.1 A leitura no topo (Fatia 9)
Um bloco **determinístico** acima do domínio Investigativo, com o raciocínio já
montado; as 25 células viram a evidência dele. **Peça própria**
(`src/diagnostico/leitura_topo.py`, casa neutra) — Painel e Resumo podem consumir
depois sem 2ª cópia; nesta fatia só a aba liga.

Cruza quatro eixos, todos já em prod: **ferida** (`ferida_de_agg`, canônica nova; o
Parecer passa a delegar) · **elo travado** (`gargalo_sequencial` + `eh_elo_travado`)
· **etapa da jornada** · **reputação em IA**.

**A saída na Localiza, que é o produto da peça:**
> A ferida está no topo (Mutualidade); o elo que trava a sequência vem da base
> (Precisão). Consertar a ferida atende quem já chegou irritado; calibrar o elo
> travado evita que cheguem assim.
> Na jornada, o volume de dor está em "Pós serviço", mas o que trava mais a
> montante é "Reservar".
> As IAs classificam Mutualidade como positiva, mas ela é a ferida (1.047
> detratores) — a vitrine está melhor que a realidade.

- **`_eixos_leitura` vira FONTE ÚNICA** das duas superfícies (Parecer + topo). A
  frase da divergência foi reescrita com a mecânica validada no v1.8. Custo
  **R$ 0,00**: a string não entra em `_facts_sintese`, então o hash não invalida.
- **Reputação em IA — UM critério só.** A ferida é poça de detrator (a propriedade
  que a elegeu), então a comparação é *a sonda reconhece a ferida × mostra melhor*.
  ⚠️ Ancorar em valência **dominante** (ou em ratio) contradiria: um subpilar com
  muito promotor E muito detrator diria "positivo" logo depois de a peça chamá-lo
  de ferida — e foi exatamente o que o 1º preview produziu.
- **Piso do render = o NÚCLEO** (ferida × elo travado), não a contagem de eixos —
  contar eixos os trataria como intercambiáveis, e não são. Sem ferida, não
  renderiza. Jornada e reputação **declaram** ausência, nunca barram.
- ⚠️ **Só 1 de 20 empresas tem jornada configurada** — o eixo degrada em quase todo
  o parque, e a peça é de três eixos na prática.

#### 4.58.2 A Fatia 10 — as células apontam, o topo explica (`de16101`)
Com o topo nomeando os dois eixos, **o mesmo par passou a aparecer QUATRO vezes na
mesma página** (topo, Q16, Q17, Q22). Cada uma estava certa isoladamente; juntas, a
página se repetia. Regra: **a leitura no topo IDENTIFICA; as células APONTAM.**

- Q16 perde o parêntese · Q17 fica só com a fração (**sem julgamento** — a tela é
  leitor puro: põe o número, não conclui) · Q11 vira direcional, sem número · Q22
  âncora na ferida.
- **Quatro células enriquecidas, custo $0:** Q3 tema × subpilar com o piso da aba ·
  Q23 encolhida ao eixo declarado (o topo já entrega o ecoado — encolher, não
  encher) · Q24 concentração por loja · Q2 ratio da etapa que trava.
- Q1 **distingue "coletou e nada mudou de faixa" de "não coletou"** — encadeava os
  dois sem verificar se houve coleta.

#### 4.58.3 ⚠️ Critério único de nomeação por página — trava
A página usava **dois critérios** para nomear "o subpilar em questão": topo e Q22
na **ferida** (max detrator); Q2-fallback e Q16 no **`pior`** (menor ratio). E qual
aparecia dependia de a empresa ter jornada configurada. Divergem sempre que o
menor-ratio não é o de mais detratores.
**Decisão: a página usa a ferida. `sig["pior"]` foi removido** (confirmado: sem
outro consumidor). Teste-chave exercita `pior ≠ ferida` e trava o critério único.

**E a consequência que a correção expôs:** a ferida é volume **absoluto** de
detrator, e isso convive com ratio saudável. No BH Airport, Qualidade da Entrega
tem 495 detratores **e ratio 1,71**. A Q2 pergunta "o que funciona e o que não" —
então ela precisou **declarar o que o número significa**, sem trocar de critério:
> *"Qualidade da Entrega concentra o maior volume de detratores (495), mas o ratio
> 1,71 ainda é positivo — o volume dói, a taxa não."*

### 4.59 O cadastro da empresa 25 — cinco defeitos empilhados (26/ago · sem código)
Cadastro do **Laboratório Marcelo Magalhães** (empresa 25, medicina diagnóstica,
Recife/RMR): 13 unidades + Facebook, Instagram, ReclameAqui e Imprensa. Entrou por
**importação de planilha**. Não coletava, e o diagnóstico consumiu uma tarde
inteira — **nenhum dos cinco defeitos é grande sozinho; empilhados, fazem parecer
falha de sistema.**

#### 4.59.1 Os cinco defeitos, na ordem em que atrapalharam
1. **O importador grava `ativo=False` em silêncio.** `excel_cadastro.py:196` —
   `_bool_pt(row.get("ativo*", row.get("ativo", True)))` tem defaults invertidos:
   coluna **ausente** → `True`; coluna **presente com célula vazia** → pandas
   devolve `NaN` → `str(nan) == "nan"` → não está no conjunto de verdadeiros →
   `False`, **sem erro nem aviso**. Resultado: **15 de 17 fontes nasceram
   inativas** — as duas ativas foram as únicas com a célula preenchida.
2. ⚠️ **O botão "coletar" aparece em local com ZERO fontes ativas.** O guard do
   template exige `tem_fontes`, não *fontes ativas*. Clicar devolve **202
   "🔄 Coletando…"** e nada acontece: `coletar_local` retorna
   `{"erro": "local não tem fontes ativas"}`, `_rodar_async` descarta o retorno,
   **sem log e sem linha em `coletas_execucoes`**. Ausência de execução exibida
   como execução em andamento — §9 do `CLAUDE.md`.
   O agrupamento repete um nível acima: *"13 locais · 0 fontes ativas"*, com selo
   verde "ativo".
3. **Dois toggles parecidos, um dentro do outro.** O da linha do **local** e o da
   **fonte** (dentro, após abrir a setinha). O de fora não avisa que não resolve o
   de dentro — e o rótulo é dinâmico (`inativar` se ativo, senão `reativar`),
   então dois cliques voltam ao ponto de partida.
4. **`Fonte.status` tem default só no ORM**, sem `server_default`. Carga fora do
   modelo grava `NULL`, a tela exibe a fonte normalmente, e **só o filtro do
   disparo repara** — em silêncio. Mesma família do `dados_hash` NULL (§4.53).
   *(Nesta empresa não ocorreu: as 17 estavam com `status='ativa'`.)*
5. ⚠️ **O resolvedor de Place ID nunca funcionou em produção.**
   `scripts/resolver_place_ids.py` lê `GOOGLE_MAPS_API_KEY`; o serviço define
   **`GOOGLE_API_KEY`**. E, exportada a chave certa, a chamada volta **403
   `API_KEY_SERVICE_BLOCKED`** — a *Places API (New)* não está habilitada no
   projeto. **Isso vale para todo cadastro feito até hoje**, não só este.

#### 4.59.2 A correção de dado — exceção declarada da §16 do `CLAUDE.md`
Conserto de dado real em produção, **não fabricação**. Registro obrigatório:

- **Objeto:** fonte 390 (google, local 381 — *Marcelo Magalhães — Boa Viagem II
  "Jardins"*).
- **Antes:** `fonte.url = "ChIJ_PLACEHOLDER"`
- **Depois:** `fonte.url = "ChIJE5sjL34fqwcRSkE8-KUwqA8"` — confirmado no banco
  (`ativo=True`, `status='ativa'`).
  ⚠️ **`local.place_id_google` permanece `None`** — a correção foi só na fonte.
  Se algum consumidor ler o campo do local, ele continua vazio.
- **Motivo:** a ficha do Google se chama **"Labmm"**. O `_overlap_nome` compara o
  nome cadastrado (*"Marcelo Magalhães — Boa Viagem II (Jardins)"*) com o
  `displayName` e corta em 34%; sem interseção de tokens o overlap é **0%**, então
  o script marcava ⚠ NOME DIVERGENTE e pulava. **Falso-positivo** — o endereço
  (R. Raul Azedo, 252, Boa Viagem, Recife/PE) confere, e a unidade tem 225
  avaliações no Google.
- **Como foi obtido:** Place ID Finder do Google, à mão. O resolvedor não pôde ser
  usado pelo defeito 5.
- **Resultado:** a fonte passou a coletar — 31 verbatins.

⚠️ **Achado de método no resolvedor (não corrigido):** a checagem de DUPLICADO
indexa **apenas as fontes com placeholder** — é cega aos `place_id` já válidos das
outras 12. Resolver uma fonte isolada pode apontá-la para a ficha de **outra
unidade** sem nenhum alarme; a conferência contra as demais é manual. E **o
dry-run gasta a API igual**: a flag `--aplicar` protege a escrita, não a chamada.

#### 4.59.3 A base resultante
**489 verbatins** (279 com texto, 210 só nota), 15 execuções concluídas, 3 erros
(todos da fonte 390 antes da correção). Por unidade, de **12 a 52** — a maioria
entre 30 e 50.
⚠️ **Duas ficam abaixo do piso de 30** (§4.56): Olinda II com 12 e Sete de Setembro
com 23. Entram no agregado; não sustentam veredito próprio.
⚠️ **A fonte de Facebook concluiu com ZERO** coletados, sem erro — vale saber se é
ausência de conteúdo raspável ou falha do conector antes de contar com ela.
**Não houve cap:** nenhuma execução parou em número redondo, `coletados == novos`,
e as duas rodadas repetidas trouxeram só duplicados.

⚠️ **`custo_apify_centavos` veio NULL em todas as execuções concluídas.** O painel
do Apify mostra **US$ 0,02 por unidade**; o sistema não grava. Campo de custo nulo
é pior que campo ausente — quem lê assume que foi grátis (§13 do `CLAUDE.md`).

#### 4.59.4 Nota comercial
A marca em Recife é **Marcelo Magalhães** (desde 1967, 13 unidades), e o grupo
controlador é o **Fleury** — um reclamante no RA escreve *"Marcelo Magalhães
(Grupo Fleury)"*. O capital relacional é local; o grupo comprou exatamente isso.
⚠️ **Isso muda quem decide, não o que se lê:** se a operação é autônoma, o diretor
local resolve; se CX e orçamento migraram após a aquisição, a conversa tem outro
endereço.
**É o melhor caso de leitura por unidade do parque** — 13 unidades do mesmo tipo,
numa cidade só, com volume comparável entre si.

### 4.60 Os dois defeitos de RA que a BEXP expôs (01-03/set · sem código)
Cadastro do **Grupo BEXP** (empresa 27). O sintoma: a coleta de RA trazia
**scorecard** com o modo salvo como "padrão (abertura)". Medido em prod: fontes
423, 424, 425 (`reclame_aqui`, `ativo=True`, `entidade_tipo=local`), três
execuções `concluido` com `coletados=1 · novos=0 · custo=6 centavos`, **0 casos e
0 verbatins** — enquanto o Google, na mesma empresa, trouxe 950 normalmente.

`coletados=1 · custo=6` é a **assinatura exata do scorecard**, não da coleta de
aberturas: `CUSTO_SCORECARD_USD = 0,05 + 0,005 = 0,055` → `round(0.055*100) = 6`
(`reclame_aqui.py:47-52` e `:369`), o `1` é o record `company`, e o modo A "não
cria caso/verbatim" por desenho (`:313-315`).

#### 4.60.1 Defeito A — o roteamento genérico ignora `ra_modo`
`reclame_aqui.coletar()` (`reclame_aqui.py:291-303`) é **alias fixo** de
`coletar_scorecard` — sem ramo, sem condicional. É o que o mapa
`src/api/coleta.py:59` liga a `reclame_aqui`. Portanto **todo** caminho genérico
(botão do local, botão da fonte, `POST /api/coleta/disparar`, noturna) manda RA
para o scorecard, qualquer que seja o modo salvo. O `ra_modo` só é lido em
`reclame_aqui.py:440` (dentro de `coletar_threads`), `:764` (`planejar_coortes`,
que no padrão devolve `{"acao": "amostra"}`) e `ui/__init__.py:3768` (guard do
botão de aberturas) — **nenhum deles no roteamento.**

O caminho do clique: `local_card.html:26` → `htmx_disparar_local`
(`ui/__init__.py:3829`) → `disparar_coleta_local_async` → `coletar_local`
(`orquestrador.py:424`) → `_coletar_fonte_direto(fid)` **sem `coletor_override`**
→ scorecard. O próprio código já nomeava o desvio em `orquestrador.py:326-327`.

⚠️ **Os três botões existem, e só o do meio faz a coleta de aberturas:** o
genérico do LOCAL diz "🔄 coletar" e promete "todas as fontes ativas"; o da FONTE
RA já se chama **"scorecard"** (`fonte_item.html:55`, honesto); e **"coletar
aberturas"** (`fonte_item.html:57-60` → `ui/__init__.py:3744`) é o único que
injeta `coletar_amostra`. **A tela da fonte é honesta; a do local não.**

🔒 **Decisão de método travada:** **NÃO ramificar `coletar()` por `ra_modo`.**
Isso transformaria a noturna e o cron diário de scorecard em coleta paga de
aberturas sem ninguém pedir — gasto silencioso, que é exatamente o que o §13 do
`CLAUDE.md` proíbe. **A correção é de TELA.**

#### 4.60.2 Defeito B — o checkbox que não submete
"coletar automaticamente" (`fonte_item_edit.html:31-32`) **não tem atributo
`name`** → nunca vai no POST. Quem persiste é `ra_coortes_ativas`, escrito pelo JS
`recalcRA` (`detalhe.html:289`): `coortesInput.value = onoff.checked ? 1 : 0`.
Com `0` gravado, `ra_padrao_off` (`ui/__init__.py:165`) desliga o modo padrão, o
botão "coletar aberturas" **nem renderiza** (`fonte_item.html:56` exige
`ra_cap_efetivo > 0`) e `planejar_coortes` devolve plano vazio
(`reclame_aqui.py:759-760`). **O operador salvou o formulário e não tinha como
saber.** A classe está no §7.

Escritores de `ra_coortes_ativas`: **exatamente dois**, `htmx_criar_fonte`
(`ui:3417`) e `htmx_salvar_fonte` (`ui:3510`), ambos por `_ra_coortes_do_form`
(`ui:3322-3335`) — que devolve **1** quando o campo falta ou vem lixo. O
importador Excel e a API REST **não tocam** o campo (deixam NULL, que o wrapper lê
como 1). Logo o `0` só pode ter vindo de um `"0"` explícito no corpo do POST, e o
único emissor desse `"0"` é o checkbox desmarcado.

#### 4.60.3 A correção de dado — exceção declarada da §16 do `CLAUDE.md`
Conserto de dado real em produção, **não fabricação**. Registro obrigatório:

- **Objeto:** fontes 423, 424, 425 (empresa 27, Grupo BEXP).
- **Comando:** `UPDATE fontes SET ra_coortes_ativas = 1 WHERE id IN (423,424,425)`
- **Antes:** `0` nas três. **Depois:** `1` nas três.
- **Motivo:** o checkbox "coletar automaticamente" não submetia; sem `coortes > 0`
  a coleta de aberturas fica desligada e o botão não aparece. O valor 1 é o mesmo
  que `_ra_coortes_do_form` grava por default — restaura o estado que a tela dizia
  ter, **não inventa configuração nova**.
- **Executado por:** Alexandre, direto no banco de prod.

⚠️ **A correção destrava o botão; NÃO conserta o defeito A.** Com `coortes=1` o
botão "coletar aberturas" volta a renderizar, mas o "🔄 coletar" do local segue
mandando RA para o scorecard. Enquanto a tela não for corrigida, **a coleta de
aberturas da BEXP precisa sair do botão da fonte**, um a um.

#### 4.60.6 ✅ A CORREÇÃO — `9a3d298` em prod + recoleta da BEXP (03/set)
**Código (`9a3d298`, suíte 1893 → 1902, sem migração):**
1. `includeInteractions: True` **incondicional** em `coletar_threads`.
   `RA_CAP_THREAD_SEGURO = 250` virou limiar de **aviso**, não de comportamento:
   acima dele coleta com a thread e loga risco de memória. 🔒 **Decisão travada:**
   degradar para texto truncado acima do cap reinstalaria o defeito em silêncio, e
   **justamente nas fontes de maior volume** — o pior lugar possível (§9).
2. **Guard de `detailFetched`** no mesmo commit: o adapter expõe o campo, o coletor
   conta em `stats["sem_detalhe"]` e o fim da coleta emite WARNING nomeando quantos
   vieram sem detalhe. `None` (schema futuro do actor) **não** é tratado como falso.
3. **Upgrade do texto em caso JÁ EXISTENTE.** Antes o verbatim só nascia no ramo
   `caso is None` — recoletar pagava o run e **nunca tocava o texto**, o que fazia
   os truncados serem irrecuperáveis por recoleta. Regra **só-sobe** (nunca troca
   íntegro por resumo) e invalida na MESMA transação: `subpilar=None` +
   `reclassificado_em`.
   ⚠️ Um `return` antecipado nesta parte pularia o bloco que zera `caso.desfecho` —
   a correção de conduta. Pego antes do merge; há teste travando a regressão.
4. `test_ra_modo_padrao_omite_interactions` **INVERTIDO** — exigia
   `includeInteractions is False` com a justificativa "payload leve". Era o defeito
   virado teste; o docstring carrega por que mudou (§14).

**Recoleta das 3 fontes da BEXP (US$ 1,42 — um caso novo entrou na 424):**

| Eixo | Antes | Depois |
|---|---|---|
| Texto | 103 em tudo | **média 1.510** (min 210, máx 5.816) · **zero truncado** |
| Conduta | `interactions_count=0` em ANSWERED | **`ainda_zerado=0`** · **fabricados restantes = 0** |
| Guard | inexistente | **`sem_detalhe=0`** nas três |

**Dois resultados que valem além do caso:**
- ⚠️ **A recoleta corrigiu texto E conduta de uma vez.** Não foram duas frentes: a
  thread real muda o `hash_thread`, o `_upsert_caso` zera `caso.desfecho`, e o
  classificador re-deriva. A conduta fabricada some como **efeito** de trazer a
  abertura inteira — o que também significa que **quem tiver o texto truncado tem a
  conduta suspeita**, e vice-versa. Um diagnóstico, não dois.
- ✅ **O guard de `detailFetched` funcionou na PRIMEIRA execução real.** É a §1 na
  direção rara: mecanismo de observabilidade **demonstrado**, não inspecionado. Se
  o actor regredir, o próximo truncamento aparece na coleta em que acontecer — não
  55 verbatins depois.

Estado ao fim do passo 3: **56 verbatins com `subpilar NULL` e casos com
`desfecho NULL`**, na fila. Embeddings **ainda são os antigos** (a PK de
`VerbatimEmbedding` é `(verbatim_id, modelo)`, sem hash do texto) — é o passo 4.

#### 4.60.5 ☠️ A LOCALIZA É BASE DE TESTE COM DADO ERRADO CONHECIDO
Medido em prod (03/set, probe dos passos 0/0b — números relatados por Alexandre a
partir da saída; não vi o dump bruto):

| Empresa | Conduta FABRICADA | Verbatins truncados |
|---|---|---|
| **Localiza (17)** | **178 casos** | **415** |
| Club Med (16) | — | 1 (ruído; fica) |
| BEXP (27) | (escopo da correção) | 55 |

**Conduta fabricada** = `Caso.desfecho = 'nao_respondida'` num caso com
`status = 'ANSWERED'`. Não é dado faltando: é **afirmação falsa sobre a conduta da
empresa**, gravada deterministicamente por `caso_classificador.py:43-45` a partir
do `interactions_count = 0` que o modo padrão devolve (§4.27.2-bis).

**Decisão (03/set):** a Localiza **morreu como caso comercial** e fica como **base
de teste**. Os 178 e os 415 **NÃO serão corrigidos** — o escopo da correção é só a
empresa 27.

> ☠️ **ARMADILHA DECLARADA — leia antes de usar a Localiza para qualquer coisa.**
> Base de teste com dado errado **conhecido** é pior que base de teste vazia:
> parece íntegra, tem volume, e é a mais tentadora para calibrar régua. É a §4 do
> `CLAUDE.md` — *nunca calibrar contra a base congelada* — com um agravante: aqui
> o defeito **não é o tamanho, é o conteúdo**, e ele mente na direção que mais
> importa (conduta e voz do cliente).
>
> **Se a Localiza voltar a ser usada para além de teste — demo, print, calibração
> de régua, exemplo em documento, contexto de LLM — os 178 e os 415 precisam ser
> corrigidos ANTES.** A sequência é a mesma do §4.60.6 (a da BEXP), com o custo
> escalado: ~415 × US$ 0,025 ≈ **US$ 10,38** de recoleta, mais a reclassificação.
> ⚠️ A parte de **conduta** é bem mais barata que a de texto e independe do Apify:
> `desfecho` é DERIVADO, então zerar os 178 e deixar o classificador re-derivar
> custa centavos de LLM — mas só depois que o `interactions_count` estiver certo,
> o que exige a recoleta. **Não zerar antes:** re-derivaria o mesmo erro.

#### 4.60.4 ⚠️ ACHADO — três marcas premium caem num pote só (não corrigido)
Os três slugs são **DISTINTOS** (confirmado por Alexandre): `bexp-jeep`,
`porsche-center-sao-paulo-oeste-bexp`, `audi-center-alphaville`. **Não é
duplicata** — são três marcas diferentes do mesmo grupo, e a leitura **por marca**
é justamente o valor comercial da conta.

Mas `coletar_threads` fixa `local_id = None` numa linha
(`reclame_aqui.py:398`), com o comentário *"RA = marca, sempre empresa-wide"*.

**A regra tem história, e ela era certa:** `src/coletor/regrao_ra.py` existe para
corrigir retroativamente o caso original — uma fonte RA pendurada num **local
falso** chamado "ReclameAqui" dentro de um agrupamento "Institucional". Carimbar
as reclamações da marca naquele pseudo-local era grão errado. O §3 do próprio
documento consagrou: *"RA é sempre empresa-wide"* (linha 178).

⚠️ **A BEXP é a forma oposta, e a regra não distingue as duas.** No caso original,
o local era ficção de cadastro. Aqui, cada página de RA **é** uma marca real e
comercialmente separada. A premissa *"RA é a voz da MARCA, não de um lugar"*
continua verdadeira — só que na BEXP **marca e local coincidem**. A regra colapsa
duas formas de cadastro diferentes. O discriminador é simples: **uma fonte RA por
empresa** → empresa-wide é certo; **várias fontes RA com slugs distintos** →
empresa-wide funde marcas que o mercado vê separadas.

**A boa notícia: a origem NÃO se perde.** `Caso.fonte_id` e `Verbatim.fonte_id`
são **sempre** gravados (`reclame_aqui.py:188` e `:245`), e `Fonte.entidade_tipo`
+ `entidade_id` mapeiam fonte → local. **Nada precisa ser recoletado**; o que
falta é só a desnormalização `local_id` que as superfícies por loja filtram.

**O que JÁ dá para ler hoje, sem uma linha de código:** o Explorar tem filtro por
fonte — `<select name="fonte_id">` no Painel (`explorar_painel.html:93`) e nos
Verbatins (`explorar_verbatins.html:61`), rotulado `conector_tipo — nome_local`.
Escolhendo a fonte, Painel e Verbatins já leem **uma marca de cada vez**.

**O que NÃO dá:** tudo que é escopo de LOJA filtra `Verbatim.local_id`
(`ui:4237`, `:4270`, `:4478`, `:4534`, `:4613`, `:4797`), que é NULL no RA. Então
as três marcas ficam fora do Leaderboard/ranking, da Previsibilidade por loja, da
governança por loja e do Impacto em R$ por loja — e, no agregado da empresa,
somam num pote só.

⚠️ **NÃO rodar `regrao_ra.py`/`corrigir_grao_ra.py` nesta empresa.** O script
existe para empurrar RA de local→empresa; na BEXP isso é exatamente o movimento
errado, e ele **apaga o `TemaCache` do agrupamento** junto.

**Medição que falta antes de qualquer proposta** (o heredoc do §4.60 já devolve):
as três fontes penduram em **três locais distintos**, ou nos mesmos? Só sei que
`entidade_tipo='local'`; o `entidade_id` das três não foi conferido. Sem isso, não
dá para dizer se o mapa marca→local já existe ou precisa ser criado.

**Direção provável (não decidida):** trocar a constante da linha 398 por
`fonte.entidade_id` quando `entidade_tipo == 'local'` preserva a marca sem
migração nem recoleta — mas **muda o grão de toda empresa com RA sob local**, o
que inclui as maduras e reabre o caso que o `regrao_ra` fechou. Exige gate
antes/depois nos moldes da §4.21 e decisão de método. **Frente própria, não
aberta.**


---

### 4.61 O Parecer para de contar a mesma fonte duas vezes (`945e438` · 04/set)

**O que a BEXP expôs.** A tese apresentava duas leituras que "se confirmam": o
ReclameAqui e "todas as fontes". Medido: dos **35 detratores** do subpilar-ferida
(Mutualidade), **26 são do RA** — e o RA é **56 de 1.006** verbatins da empresa
(**5,6% da base**). A segunda leitura é **74% a primeira**. O agregado não confirma
a fonte: ele a **contém**. **Fora do RA sobram 9 detratores para 2 promotores** — o
sinal existe, mas é outro sinal, com outra ordem de grandeza.

⚠️ É a §7 do CLAUDE.md pela porta dos fundos: não são duas fontes discordando, são
**duas apresentações do mesmo dado** vendidas como corroboração. E a forma "duas
leituras independentes convergem" é **exatamente o que dá autoridade** ao número no
Parecer — o defeito estava no lugar de maior alavancagem retórica da peça.

**As cinco correções (itens 1, 2, 3, 5a, 5c · 4 e 5b viraram §6.25 e §6.26):**

1. **`_ferida_por_fonte()`** decompõe det/prom do subpilar-ferida **por conector**:
   totais, fonte dominante, peso dela, e det/prom **sem** a dominante. Entra em
   `_facts_sintese` como `ferida_por_fonte`. Sem isso o LLM **não tinha como saber**
   que contava duas vezes — a instrução no prompt sozinha seria pedido de bom
   comportamento, não informação. O ratio de cada recorte fica com quem lê
   (`calcular_ratio`, régua única — §8).
2. **Regra travada no prompt:** `dominante_pct > 50` → **proibido** apresentar o
   agregado como confirmação, corroboração ou segunda leitura; o peso tem de ser
   **nomeado**. O ratio agregado pode aparecer — vendê-lo como independente, não.
   `det_sem_dominante == 0` → dizer que fora daquela fonte **não há sinal**, jamais
   inventar convergência.
3. **A dek deixou de ser literal:** conta **INSTRUMENTOS distintos**, derivado do
   dado. "Voz pública" e "conduta" saem **ambas do RA** e contam **uma vez**. Com
   uma só leitura, a copy não promete convergência.
   ⚠️ Era o mesmo erro da tese, uma camada acima: a dek **contava superfícies de
   exibição** achando que contava fontes de evidência.
5a. **`virg` nos QUATRO decimais do impresso.**
   ⚠️ **Correção do meu diagnóstico inicial:** não foi "tela varrida, impresso
   esquecido" (§11). `virg` está em **5 impressos e 3 partials** e **zero** vezes no
   `parecer.html` — **a peça INTEIRA ficou fora da varredura da §4.57.** A §11 diz
   *"varra tela E impresso"*; o que faltou aqui foi a §5: **quem consome, e em que
   momento** — a varredura passou por arquivo, não por consumidor.
5c. **População dos 45%:** *"dos consumidores INSATISFEITOS"*, não *"consumidores"*.
   Trocar infla — e com a fonte (BrightLocal LCRS 2026) citada ao lado, **infla com
   aparência de lastro**. Corrigido na manchete e nos facts.

**Custo (§13):** facts + bump `PROMPT_SINTESE_VER` (`v1.9-vitrine-estado` →
`v2.0-fonte-dominante`) invalidam o `dados_hash`. **5 pareceres × R$ 0,09 = R$ 0,45**,
na primeira abertura de cada. Aprovado antes.

**7 testes. Sem migração. Suíte 1957 → 1964. Live em `945e438`.**

⚠️ **Dois defeitos MEUS nesta fatia, ambos de processo:**
- **`| virg` derrubou 22 testes** e o meu arquivo novo **passava** — eu registrara o
  filtro localmente. Compensação local de um problema global; conserto foi nos
  harnesses, **não no template** (`| virg` é a regra da casa). Virou a §6.27.
- **Implementei e commitei direto na `main`**, sem branch. Nada fora empurrado, e a
  forma foi restaurada antes do push (branch no commit → `main` de volta ao SHA de
  prod → FF-merge), de modo que o histórico ficou idêntico ao do protocolo. Mas o
  **PARE aconteceu com o commit já na `main` local** — reportado, não descoberto.

**Conferência pós-deploy (Alexandre), três gates:** `26 de 35` na decomposição ·
`9 para 2` sem a dominante · `ReclameAqui` **uma vez só** na dek.

---

### 4.62 A regressão do ratio e a essência reescrita (`ada97fa` · 04/set)

**Duas superfícies, o MESMO defeito: a camada de DADO decidindo o que é da camada
de EXIBIÇÃO.** Abertas pelo Alexandre no mesmo turno, fechadas na mesma fatia.

#### 4.62.1 O ratio — regressão introduzida pela `4.61`
`parecer.py` devolvia `"0,06"` (string já com vírgula) e a `4.61` aplicou `| virg`
por cima; `virg` faz `float(x)` → `ValueError` → `"—"`. Saiu impresso
**`"o ratio é — — 35 detratores, 2 promotores"`** — o placeholder mais o traço
literal da frase — em **duas** superfícies (card "A voz pública" e Ato 2 ·
Intensidade). Antes de `945e438` saía `0,06`.

⚠️ **A varredura pedida achou um TERCEIRO campo**, armado e invisível:
`ato2a.nota_media` também saía com `else "—"` e o template também aplica
`| virg(1)` — não aparecia porque `virg("—")` devolve `"—"` **por acaso** (mesmo
`except`). Fora de `parecer.py`, **nada mistura as duas camadas**; e
`impacto_rs.py:183` **já documentava o idioma certo** (*"`None` → `None`, o template
decide o `—`"*). O idioma da casa estava certo: `parecer.py` era o fora-da-curva.

⚠️ **Por que 1964 testes verdes não pegaram:** `"—"` é texto bem-formado.
`test_montar_dados_degrada_sem_dado` **exigia** `ratio == "—"` — a asserção não
tolerava o placeholder, ela o **pedia**. Defeito virado teste, como o
`test_ra_modo_padrao_omite_interactions` da §4.60. Invertido, com o porquê no
comentário. **Os testes novos travam o TIPO**, e foram provados contra o código
defeituoso: reinstalei os dois defeitos, 5 dos 7 falharam.

#### 4.62.2 A essência — o LLM trocou o juiz declarado
`parecer.html` preferia `d.sintese.essencia` sobre o literal do cadastro, e o prompt
mandava *"cada campo REESCRITO em 1-2 linhas"*, sob o rótulo **"A essência
declarada"**. **Medido em prod na 27**, os três campos divergiam, e a visão mudou de
sentido:

| | texto |
|---|---|
| **cadastro** | "de acordo com os nossos indicadores e das montadoras" |
| **impresso** | "reconhecido por clientes e montadoras" |

A empresa declara ser medida pelos **próprios indicadores e pelas montadoras**; o
impresso a fez prometer **reconhecimento pelo cliente** — num Parecer cujo **Ato 3
acusa exatamente falha com o cliente**. Atribuiu-se a ela uma promessa que não fez,
na direção que o próprio relatório contradiz. E **mudava entre gerações sem edição
no cadastro**: cada re-síntese parafraseia de novo, sem diff, sem log, sem hash — o
`dados_hash` cobre os **fatos de entrada**, não a prosa de saída.

**Decisão do Alexandre (opção 1, sem discussão):** o Ato 1 imprime **sempre** o
literal; `essencia` sai do prompt (8 → 7 saídas) e da síntese. A opção de manter a
paráfrase com outro rótulo foi **recusada** — deixaria duas versões da missão na
mesma página e mais uma superfície onde o LLM fala sobre o declarado. *"Se o texto
do cadastro estiver ruim, eu edito o cadastro."*
⚠️ **O teste trava OS DOIS lados:** que o literal aparece, **e** que a paráfrase de
um **cache antigo** não vence. Tirar do prompt não bastava — os 5 pareceres já
cacheados ainda carregam a chave `essencia`, e quem tem de recusá-la é o template.
`essencia_declarada` **continua** como ENTRADA: o item `ausentes` depende dela.

**Custo: R$ 0,45** — 5 pareceres × R$ 0,09, na primeira abertura de cada.
`PROMPT_SINTESE_VER` **bumpado** de `v2.0-fonte-dominante` para
`v2.1-essencia-literal`, invalidando o `dados_hash` (`parecer.py:676`).

⚠️ **Eu propus NÃO bumpar, e a decisão do Alexandre foi bumpar.** Meu argumento:
a saída removida não é lida por ninguém, o produto não muda, e o bump custaria
R$ 0,45 por nada. **O argumento de custo estava certo e a conclusão errada.** Uma
versão cobrindo **dois textos de prompt** é a divergência silenciosa que esta fatia
inteira estava consertando — mesma família do `dados_hash` que não distingue
medido-zero de não-medido (§9) e das duas camadas formatando o mesmo decimal. E,
nas palavras dele: **"registro no doc serve para quem lê o doc; a versão serve para
quem lê o código — não são substitutos."** Eu tinha tratado o registro como
substituto da regra.

⚠️ **O agravante, encontrado ao aplicar o bump:** a regra **já estava escrita na
linha imediatamente acima da constante** — *"Bump ao editar o prompt."* Não foi
desconhecimento: **raciocinei para fora de uma regra que estava na tela**, com um
argumento de custo. É o §0 do `CLAUDE.md` na forma mais literal — *conhecer a
classe de erro não protege contra ela*. O comentário da constante agora carrega o
episódio e a cláusula que faltava: **sem exceção por custo; o custo entra na mesa
(§13), não no lugar da regra.**

**Tokens:** entrada praticamente igual (**+2**) — o texto removido foi compensado
pela regra que entrou no lugar. A economia é de **saída** (3 campos que o LLM deixa
de gerar); **não convertida em reais**: não há tabela de preço no código, e os
R$ 0,09/parecer foram **MEDIDOS**, não calculados.

**6 testes novos. Sem migração. Suíte 1964 → 1971.**

⚠️ **Erro meu, encontrado sozinho:** os dois comentários novos apontavam `:991`, e o
`black` moveu as linhas para `:999`. Corrigido antes do commit — é a §3 na forma mais
banal: referência tem forma de fato apurado.

### 4.63 Avaliador de documentos (`a8a04fc` · 12-13/out · só admin)

**O que é.** O admin sobe uma peça do relacionamento (proposta, apresentação, PDF ou
`.pptx`) ou cola o texto de uma conversa, diz em uma linha o que é a peça e para que
serve, e recebe por subpilar **forte / falta / melhorar**, cada afirmação com o trecho
citado e **conferido literalmente** no texto extraído. Desenho completo em
`docs/AVALIADOR_ESPECIFICACAO.md`.

**Como chegou aqui.** A especificação nasceu no claude.ai, sem o repositório, e passou
por nove versões. Em 12/10 foram construídas seis fatias (tipos de peça, vereditos,
bibliotecas por id). Em 13/10 o Alexandre achou o desenho complicado demais e escolheu
a **direção 1**: a régua é o **capítulo 2 do Manual, literal**; saem tipos, vereditos
e bibliotecas por id; as bibliotecas dos autores viram **pistas** nos 12 subpilares
(L1 para documento, L3 para conversa); entra texto colado.

**Medido (Office Total, 4 páginas, banco descartável, câmbio fixo R$ 5,80):**

| Leitura | Modo | Itens | Citações conferidas | Custo |
|---|---|---|---|---|
| probe | única | 23 | 24/24 | ≈ R$ 0,46 ⚠️ NÃO MEDIDO¹ |
| 1-2 | única | 26 / 26 | 24/24 · 28/28 | R$ 0,53 cada |
| 3 | por pilar, sem limite | 52 | 51/51 | R$ 1,42 |
| 4 | por pilar, limite com nova tentativa | falhou (orçamento) | n/a | R$ 1,26 |
| 5 | por pilar, limite com nova tentativa | 35 | 35/36 | R$ 1,05 |
| 6-7 | por pilar, versão final | 29 / 34 | 31/31 · 39/39 | R$ 0,95 · 0,85 |

¹ **NÃO MEDIDO:** US$ 0,08 arredondado no relatório daquele dia, convertido a R$ 5,80. O
banco desse teste não foi guardado; não há como conferir. Itens e citações da linha
vêm do mesmo relatório. As demais linhas foram lidas do banco do preview em 13/10.

Critério de "núcleo estável" (6 × 7): o mesmo achado no mesmo subpilar nas duas
leituras. As duas trazem a contradição "reuniões trimestrais × mensais" no P1 e a conta
em reais da Lei do Bem no Pa2; o que varia são itens de margem. A **única** saiu rasa
nas três leituras (probe, 1 e 2): P3 com um item só; o melhor item do Pa2, a conta em
reais, apareceu na 1 e sumiu na 2.

**Decisões do Alexandre (13/10):** por pilar é o padrão **no código**; três itens por
subpilar (excedente guardado como descartado, a tela conta); contradição interna sempre
entre os três do P1; conta começada é conta terminada; P3 fica como está; repetição entre
pilares não se mexe mais (é ruído); teto US$ 20 por empresa; **merge liberado sem a
leitura humana e sem a segunda peça**, porque a tela é só admin. A Office Total não
calibra mais nada (sete leituras).

**Reversão provada** em Postgres local: código antigo falha no `alembic upgrade head`
(`Can't locate revision identified by 'a8c9d0e1f2b3'`) sem tocar o banco. ⚠️ **NÃO
MEDIDO:** que o Render, com o pre-deploy falhando, mantém a versão nova no ar é
**dedução** a partir de `set -euo pipefail` em `scripts/deploy_pre.sh` e de uma nota de
sessão anterior sobre o Render, fora deste repositório; nenhuma reversão foi testada no
Render. Código antigo
**com o arquivo da migration mantido** passa sem fazer nada, e o app sobe. As outras
reversões não pedem deploy: teto 0 desliga; `AVALIADOR_MODO=unica` volta à chamada única.

**71 testes próprios. Migration aditiva `a8c9d0e1f2b3`. Suíte 2044. Live em
`a8a04fc` (14 commits, `7fe0662` → `a8a04fc`).** Leituras 6 e 7 exportadas **fora do
repositório** (conteúdo da proposta com preço e nome de cliente), como registro da
medição de estabilidade. Não servem de comparação com gabarito: a peça está queimada
(abaixo).

⚠️ **A Office Total está QUEIMADA como gabarito, para os dois autores.** Em 12/10 o
Alexandre e o Dener viram juntos a leitura do modelo e depois concordaram com ela. Isso
é **concordância, não medição**, e não serve de gabarito. O único pedaço independente é
a linha do preço (soma e conta da Lei do Bem), que qualquer um confere sozinho na peça.
O Grupo BEXP também não serve de gabarito (decisão do Alexandre, 13/10).

**Aberto para liberar a cliente:** o **gabarito**, que é uma leitura humana de uma peça
da Loyall ainda não lida por ferramenta nenhuma, feita antes de qualquer resultado
existir (Office Total e BEXP não servem; trava no §7); uma
segunda peça e uma conversa real colada (a L3 nunca rodou paga); a frase de aviso
revisada como texto de consentimento; teto global e custo por cliente; a fatia que tira
o "só admin"; a fatia do Word (.docx). Fora da frente, separados: `requirements-dev.lock`
desatualizado; abas escondidas do Explorar abrem por endereço direto (achado de 12/10).

⚠️ **Defeitos MEUS nesta frente, todos reportados antes de alguém perguntar:**
- **Validei a v1 da especificação contra o prompt do classificador**, não contra o
  Manual, e chamei de divergência o que o Manual sustentava (A1, A2, Pa2). Revertido.
  Virou a regra: conceito de subpilar para superfície nova vem do Manual.
- **O exemplo da regra "falta não nega o que a peça tem" saiu do comentário do
  Alexandre sobre a própria Office Total**, e a leitura seguinte o reproduziu quase
  literal. A peça deixou de servir para medir essa regra. Trava nova no §7.
- **A leitura 4 descartou os itens dos quatro pilares, já pagos**, porque só o resumo
  estourou o orçamento. Corrigido (falha só no resumo guarda os itens). Trava nova no §7.
- **Usei câmbio de R$ 5,22 num relatório e R$ 5,80 no outro.** Fixado R$ 5,80 em todos.
- **A estimativa de custo contava 4 caracteres por token**; medido 3,1 em português.
  Corrigido para 3.

⚠️ **Erro da especificação feita no claude.ai, registrado a pedido do autor (13/10):** em
12/10 ele afirmou que cinco subpilares tinham sido estreitados (eficácia operacional,
proatividade, mutualidade, comprometimento e exemplo), comparando contra os **títulos de
um slide**, não contra o Manual. Aberto o capítulo 2, quatro dos cinco estavam certos;
só o A1 era desvio de verdade. Custou uma hora e quase provocou mudança no modelo dos
autores. Mesma família dos cinco acima: **dedução tratada como fato conferido.** Da
mesma família, os dois casos do mesmo autor apontados por mim em 12/10 (até aqui fora
deste documento): o número "24 divergências"
atribuído a mim, e o gabarito dos 8 documentos descrito como "lido à mão" quando foi
gerado por leitores-modelo.

### 4.64 Avaliador: página, Word, PDF honesto e o forte de volta (14-15/out · só admin)

Cinco leituras pagas (8 a 12), **R$ 4,25** a R$ 5,80/US$. Banco descartável do preview,
empresa fictícia; nada em produção. Números da tabela lidos do banco do preview em 15/10.

| Leitura | Peça | Pedido | Itens (forte/falta/melhorar) | Citações | Custo |
|---|---|---|---|---|---|
| 8 | proposta BEXP v9 (PDF) | v9-pilar | 30 (7/19/4) | 28/30¹ | R$ 0,87 |
| 9 | loyallcompany.com (página) | v9-pilar | 28 (3/17/8) | 25/25 | R$ 0,89 |
| 10 | loyallcompany.com (página) | v10-pilar² | 28 (4/16/8) | 29/30 | R$ 0,89 |
| 11 | Loyall-PDPA-Proposta-Parecer.docx | v11-pilar | 25 (0/18/7) | 24/24 | R$ 0,74 |
| 12 | a mesma .docx | v12-pilar | 34 (9/16/9) | 31/31 | R$ 0,86 |

¹ As duas não conferidas são frases reais que o pypdf extraiu sem espaço
("respostaésempre"); foi o que abriu a frente do PDF colado. ² Pedido com a regra "número da seção só na
citação", **desfeita** (abaixo).

**O que entrou (código; SHAs no §8):**
1. **PDF ilegível não vai ao modelo.** O resumo executivo do próprio app (WeasyPrint)
   sai do pypdf com um caractere nulo antes de cada letra e passava pela checagem de
   página sem texto: o modelo leria lixo e a tela não avisaria. Página com 20+
   caracteres de controle e mais de 2% das letras vira "sem texto legível"; arquivo
   inteiro assim é recusado antes do gate. Varredura de 150 PDFs locais.
2. **Endereço de página pública.** Uma página por vez; a tela diz qual endereço foi lido
   (depois de redirecionamento). Guarda de rede: só http/https nas portas 80/443, todos
   os IPs públicos (inclusive IPv4 escondido em IPv6: o Python tinha `64:ff9b::a00:1`
   por público), redirecionamento revalidado a cada salto, sem cookie, tempo e tamanho
   limitados. **Aceito pelo Alexandre:** a troca de DNS no meio da busca (DNS
   rebinding) fica aberta enquanto a aba for só admin; volta para a lista antes de
   liberar a cliente. O site da Loyall expôs dois defeitos consertados: título que
   embrulha bloco inteiro (Elementor, 802 caracteres como nome de seção) e "seção 22" no
   texto do item.
3. **Word (.docx), por seção.** Corpo e tabelas entram; cabeçalho, rodapé, comentários,
   notas, texto oculto e sumário automático ficam de fora. **Alteração marcada vale como
   está:** riscado não entra, inserido entra (3 arquivos reais: 0 de 49 riscados
   vazaram, 0 de 74 inseridos faltaram). Título por estilo **ou** parágrafo curto (até
   60 caracteres), todo em maiúsculas, sem ponto final; título repetido leva a ordem
   ("(2ª)"). .doc, .rtf, .odt e Office com senha: recusa com instrução. Numeração
   automática de cláusula não aparece no texto (fica para depois de 29/10).
4. **PDF por dois extratores.** pdftotext (poppler, programa à parte, GPL aprovado pelo
   Alexandre: executado como programa de fora, não embutido; se o app virar produto
   licenciado a terceiro, volta à mesa) e pypdf; fica o de menos página ilegível e menos
   palavra colada. Os dois colados = recusa com o número na tela. Em 148 PDFs locais
   nenhum perdeu texto; 4 recusados passaram a ser lidos com razão. **Aceito:** o corte
   de 1% NÃO está calibrado (maior limpo 0,21%; nenhum PDF real colado nos dois); par
   colado que se repete 3+ vezes escapa; Docker não testado localmente, provado pelo
   `/healthz` (`"pdftotext": true`).
5. **Forte de volta.** Leituras 6, 7 e 11: 0, 1 e 0 fortes (Office Total e a proposta em
   Word); as 8, 9 e 10, com o mesmo pedido, tiveram 7, 3 e 4, então o zero não era
   universal. Causa: a regra "três itens,
   do que mais muda a peça" faz buraco sempre ganhar de acerto. Pedido: "se a peça
   responde alguma coisa no subpilar, pelo menos um dos três é forte"; código: o forte
   que veio depois do terceiro fica com a vaga. **Medido na leitura 12:** 9 fortes em 12
   subpilares; os sem forte (D1, D3) são os em que a peça não responde nada, e o Pa3 é
   discutível. Combinado antes: se viesse zero de novo, não haveria quarta redação; o
   forte passaria a ser pergunta própria por subpilar.
6. **Citação achável.** "seção N" no texto do item vira o título (código); citação de
   linha de tabela aparece célula por célula e linha por linha (o "|" é nosso).

⚠️ **Regra no pedido falhou três vezes nesta frente, e uma vez segurou.** "Número da seção
só na citação" foi medida e piorou (7 de 28 → 11 de 28 itens com número): desfeita e
trocada por código. Segundo o autor do brief de 14/10, duas mudanças anteriores também não
seguraram o que prometiam (não reconferido aqui). A do forte segurou (leitura 12). Trava no §7: mudança no pedido só vale medida.

⚠️ **Divergência de mérito entre leituras da mesma peça.** Na proposta em Word, a leitura
11 diz que a garantia de devolução "transfere o risco ao cliente" (Pa2, melhorar); a 12
diz que ela "inverte o ônus" (Pa2, forte). **Leituras diferentes da mesma peça podem
divergir no mérito, não só na seleção.** Não é repetição entre pilares (que é cosmética):
é o veredito mudando de lado. Talvez não tenha conserto por regra, porque a ambiguidade é
da peça. **Regra de operação para 29/10: uma leitura por peça** (trava no §7).

**Observação para o preview, não para mexer agora:** na leitura 12 a mesma garantia é
forte em três subpilares (P2, D2, Pa2). No envelope, o mesmo fato elogiado três vezes
parece enchimento.

⚠️ **Defeitos MEUS nesta frente:**
- **Abri um arquivo da Tech Mahindra** ("TM x HRST", que passou pelo filtro de nomes
  "tech|mahindra|ambev") duas vezes, na contagem de seções dos Word locais. Só contagem
  local; nada gravado no app, no banco, no repositório ou nos testes. Antes, um PDF da
  Tech Mahindra entrou na contagem de caracteres de controle. Sem consequência (decisão
  do Alexandre); trava no §7.
- **Escondi 50 linhas do resultado** da conferência dos PDFs com um filtro de avisos que
  comia as linhas "(pypdf)". Percebido pela soma (98 de 148) antes de concluir; refeito.
- **Push negado pelo modo automático do Claude Code**: o merge passou a ser rodado pelo
  Alexandre, uma etapa por vez.

**A observação do autor do claude.ai que estava certa:** o "marcapromete" que ele viu no
parecer é do pypdf 5.9.0; o 6.20.1 (produção) põe a quebra de linha. O parecer não chega
colado ao app; a proposta BEXP v9 chega, mesmo no 6.20.1.

**Aberto:** PDFs dos caminhos da Apple (Keynote, Pages, Word e PowerPoint para Mac,
Safari, Canva) para calibrar o corte de 1%; numeração automática de cláusula no Word;
especificação v3 (`docs/AVALIADOR_ESPECIFICACAO.md`).

### 4.65 Avaliador: ligadura, bloqueio de página e coerência do forte (15/out · só admin)

**1. Ligadura no PDF do Mac (`0aae9ee`, Live 15/10 13:39).** Medido em quatro PDFs de
calibração (Keynote, Pages, PowerPoint e Word para Mac; o "Safari" era cópia byte a byte do
Keynote): a régua de coladas deu 0 nos quatro, mas o pdftotext arranca o "fi" de dentro da
palavra no Keynote e no Pages ("Con guracao", "uma la", "ao nal", e o "fi" solto adiante)
e o pypdf devolve o caractere único U+FB01. O escolhedor empatava em zero e ficava com o
pdftotext, o pior dos dois. Relatado pelo autor do brief: na leitura de produção do
keynote.pdf (15/10 15:04 na tela, em UTC; 12:04 em Brasília, `0f58a84`), 7 das 21 citações saíram com palavra quebrada.
Conserto: ligadura desfeita na saída dos dois extratores; medida nova **ligadura perdida**
(palavra que o outro extrator tem inteira e este tem só o resto sem as letras da ligadura,
mais cada pedaço solto); escolhedor soma coladas + ligadura perdida, empate no pdftotext.
Medido antes de construir: pdftotext 5/5/0/0 palavras perdidas (+3 e +5 pedaços soltos no
Keynote e no Pages), pypdf zero nos quatro. Keynote e Pages passam ao pypdf; PowerPoint e
Word ficam no pdftotext. Os quatro PDFs entraram em `tests/dados/pdf_mac` (texto inventado,
sem autor nos metadados nem no XMP). Sete mutações, sete mortas.
**Limites aceitos:** lista de ligaduras é a observada (ff, fi, fl, ffi, ffl), fora dela passa
sem aviso; coincidência de resto conta ponto falso; PowerPoint e Word decididos por empate
em zero: as 13 coladas do pypdf no PowerPoint ("relatorio·executivo") são invisíveis às
duas réguas, e arquivo em que o pdftotext cola e o pypdf não erra o desempate sem aviso.
**Pendência:** alargar a régua de coladas exige calibração própria. O corte de 1% segue
**sem calibração** (os quatro deram 0% no melhor extrator).

**2. Página que recusa leitor automático (`b90875f`, Live 15/10 20:21).** O Alexandre
recebeu "pede senha ou bloqueia" em grupocarbel.com.br. Medido: o balanceador da Amazon
(`awselb/2.0`) responde **403** ao agente do app, a "Mozilla/5.0" sozinho, ao curl e ao
python-requests, e **200** a um Chrome completo (sobrariam 2.115 caracteres, mínimo 300).
Reproduzido de endereço residencial, então não é o IP do Render. A mensagem nunca vinha de
pouco texto (essa já era outra). Conserto: 401/407 = "a página pede senha"; 403 = "o site
recusa leitura automática", com o porquê de o PDF funcionar; agente com contato
(`+https://loyallcompany.com.br`). **Recusado:** o app se passar por navegador. Motivo
(Alexandre): quem usa a ferramenta nem sempre é o dono do site, e passar por cima do
bloqueio faz dela raspador de página; o custo de não fazer é imprimir como PDF.

**3. Coerência do forte (`0517adb`, Live no deploy de `63c3f69`, `/healthz` 15/10 21:00;
não resolveu, ver §4.66).** Relatado pelo autor do
brief: na leitura de 15:04 (horário da tela, ainda em UTC; 12:04 em Brasília) o forte do P2 dizia que a garantia dá "um parâmetro concreto" e o
melhorar, citando a mesma frase, que "não define o que é esse indicador"; na leitura de
22:51 (19:51 em Brasília) do mesmo arquivo não se repetiu (uma em duas; horários como
relatados, não conferidos no banco; tabela das dez leituras no §4.66). A frase pedida mandava "deixar o subpilar sem forte", o que brigava com a regra
do forte (subpilar respondido tem forte): parei e reportei. **Decisão:** vence a regra do
forte; a frase nova substitui a regra antiga forte × falta e cobre os três tipos; só no
`sistema.md` (regra repetida em dois arquivos diverge); pedido `avaliador-v12` /
`avaliador-v13-pilar`. **Brecha aceita:** `_forte_fica` promove um forte desmentido que
venha como 4º item; não se trava em código (contradição é julgamento) nem se tira a
promoção (desfaria o conserto da leitura 11). **Verificação:** leitura paga depois do
merge, com o desfazer na mão (`git revert 0517adb`). ⚠️ Isso inverte a ordem da trava
"mudança no pedido só vale medida" do §7, que pede a leitura **antes** do merge; a ordem
foi decisão do Alexandre nesta frente.

⚠️ **O que quase deu errado, duas vezes no mesmo dia:** a especificação da ligadura trazia
uma tabela de resultado ("keynote e pages passam ao pypdf…") apresentada como conferência
e nunca rodada; a medida proposta, rodada, punia o extrator certo no PowerPoint e não via
nada no Keynote. Depois, o número que **eu** previ para o Pages (7) estava errado: era 5;
confundi palavras com pedaços soltos. Os dois foram pegos porque a medição veio antes do
código. Trava no §7.

### 4.66 Horário de Brasília, o forte contraditório encerrado no pedido, apagar leitura (15-16/out)

**1. Horário de Brasília (`6c58d42`, Live 15/10 21:50).** O banco grava em UTC (57 colunas
com `default=utcnow`) e a tela mostrava UTC: +3 h. Relatado pelo Alexandre antes de 15/10
e não registrado; voltou como "novo". Conserto só de exibição, banco intocado, sem migração:
filtro `| hora_br` e `para_brasilia` (`src/utils/fuso.py`, America/Sao_Paulo fixo; `tzdata`
no lock) em cerca de 23 templates, nos quatro PDFs (com "(horário de Brasília)"), nos avisos
de cooldown, no mês do Parecer, na Visão Financeira e no histórico do Excel de verbatins.
Trava: `tests/test_fuso_exibicao.py` falha com `.strftime(`/`[:16]` em template fora da
lista `DATA_DA_FONTE`. **Pendente de decisão:** datas de FONTE não convertidas e com fuso
misto (o `created` do RA vem às vezes sem fuso, às vezes com Z, na mesma coluna; redes
sociais usam `datetime.fromtimestamp()` sem fuso, no fuso do servidor). Opções: declarar na
tela, gravar em UTC daqui para frente, ou conferir primeiro o fuso do RA com um caso real.
Também: competência da sonda de IA por `date.today()` do servidor.

**2. Forte × falta no P2 do keynote: três tentativas no pedido, caminho encerrado.** O
defeito: o forte do P2 chama a garantia de "parâmetro concreto" e a falta do mesmo subpilar
diz que o indicador não está definido. Dez leituras do `keynote.pdf`, medidas pelo
Alexandre (horário de Brasília), cinco com contradição:

| Versão do pedido | Leitura | Contradição no P2 | Fortes nos doze subpilares |
|---|---|---|---|
| antes da regra de coerência | 15/10 12:04 | sim | 3 |
| antes da regra de coerência | 15/10 19:51 | não | 4 |
| `0517adb` | 15/10 21:54 | não | 7 |
| `0517adb` | 15/10 21:56 | sim | 6 |
| `05daf9b` | 16/10 21:08 | sim | 10 |
| `05daf9b` | 16/10 21:10 | não | 8 |
| `05daf9b` | 16/10 21:15 | sim | 7 |
| `2b01beb` | 16/10 22:06 | sim | 4 |
| `2b01beb` | 16/10 22:08 | não | 3 |
| `2b01beb` | 16/10 22:10 | não | 3 |

⚠️ **As duas primeiras não são comparação limpa:** tinham descrições diferentes, uma delas
com texto no terceiro campo, e a de 12:04 rodou antes do conserto da ligadura (`0aae9ee`,
Live 13:39). As oito seguintes têm a mesma descrição e o terceiro campo vazio. A contagem
"nove leituras" que circulou em 16/10 estava errada: são dez.

As três tentativas, em ordem:
- `0517adb`: frase de coerência só no `sistema.md`. Medido no pedido capturado das cinco
  chamadas: a frase chegava ao modelo, no começo; a obrigação do forte aparecia duas vezes,
  uma no fim da mensagem, logo antes da resposta. Duas leituras: 21:54 sem contradição,
  21:56 com.
- `05daf9b` (Live 16/10 21:04): a mesma frase também no `pilar.md`, colada à obrigação do
  forte nos dois arquivos; trava `tests/test_avaliador_prompts.py` falha se as cópias
  divergirem ou se separarem. Pedido `avaliador-v13` / `avaliador-v14-pilar`. Não mudou nada.
  **Para o registro:** a decisão de não duplicar a frase (15/10) foi do Claude e estava
  errada; o motivo da reversão é posição, não redação.
- `2b01beb` (Live 16/10 21:45): exceção dentro da regra do forte, nos dois arquivos ("a
  exceção é quando o único forte possível seria desmentido por outro item do mesmo
  subpilar: nesse caso o subpilar fica sem forte"). Pedido `avaliador-v14` /
  `avaliador-v15-pilar`. **Para o registro:** essa saída tinha sido tirada por decisão do
  Claude em 15/10, com base numa única leitura. Critério escrito antes de rodar: qualquer
  leitura abaixo de 6 fortes, desfaz. As três ficaram abaixo; revertido em `bb6121b` (Live
  16/10 22:17), que volta o pedido ao do `05daf9b` (`avaliador-v13` / `avaliador-v14-pilar`).

**O que se aprendeu:** a exceção funciona, mas não fica onde foi colocada. Nas duas leituras
sem contradição o P2 ficou sem forte, como previsto; o modelo passou a deixar sem forte
também o D2, o Pa3 e o A3, que tinham forte nas três leituras anteriores. A instrução é
grossa demais para o alvo. Diagnóstico do Alexandre: no P2 dessa peça não há nada
genuinamente bom além da garantia defeituosa, e a obrigação do forte empurra o modelo para o
único candidato; não é desobediência, é ordem sem saída.

**Decisão (Alexandre, 16/10):** o caminho do pedido está encerrado para este defeito; nenhuma
das três tentativas resolveu sem custo maior que o problema. Passa a existir como **item fixo
da conferência humana na revisão do parecer** (forte que a falta ou o melhorar do mesmo
subpilar desmente) e como ideia registrada, não construída: **conferência em segunda passada
do modelo, subpilar a subpilar, depois de 29/10**.

**3. Apagar leitura (`f6b1634`, `f9cadd5`, Live 16/10 22:14).** O aviso da tela prometia
apagar o texto ao concluir ou em 7 dias, mas o registro da leitura ficava para sempre e
ninguém conseguia removê-lo. Agora "Apagar leitura", no pé da página da leitura, com
confirmação uma vez: saem descrição, nome do arquivo, resumo, itens com trechos, texto, hash
e páginas sem texto; ficam empresa, data, custo, tokens, modelo e versões, com a situação
`apagada`, fora da lista e 404 em toda rota. **Por que a linha fica (opção 1, Alexandre):**
o teto mensal soma o `custo_usd` destas linhas; apagar a linha devolveria gasto ao teto. O
que some é a peça do cliente; o que fica é o registro de gasto da Loyall, que não é dele. A
opção 2 (tabela própria de gasto, com migração) continua possível. Recusado com a leitura na
fila ou lendo. O aviso do formulário passou a dizer que a leitura inteira pode ser apagada.
A coluna de situação voltou a ser só Na fila, Lendo, Pronta ou Falhou; o texto apagado se diz
na página da leitura, com o porquê de não haver "Reler com esta descrição".

### 4.67 Avaliador: a saída nova, um veredito por subpilar (17/out · só admin)

**Por quê.** O defeito forte × falta (§4.66) resistiu a três tentativas medidas no pedido: o
defeito era da forma (três itens soltos podiam julgar a mesma coisa de jeitos opostos), não da
redação. E o Lastro nunca tinha chegado ao Avaliador: ele recebia só a frase de abertura do
Manual. Especificação de conteúdo do Alexandre e do Dener (`docs/ESPEC-avaliador-saida-nova.md`,
v2), técnica no `docs/AVALIADOR_ESPECIFICACAO.md` (v4).

**A forma.** Para cada subpilar, um veredito: Sim, Parcial ou Não; onde está ou o que falta,
com trecho; o que deveria ter. O parecer vem na ordem: a peça situada (tipo, leitor, situação,
o que foi lido), achados que atravessam, contradição interna, Lastro, posições vagas, placar, os
doze. **Código, não modelo:** a cobertura (o modelo não sabe o que não recebeu; perguntado,
inventa), o placar, as posições vagas e o ponto de partida do Lastro (o pilar mais baixo com
qualquer subpilar fora de Sim). Nome declarado na tela, igual ao resto do app.

**Quatro fatias, cada uma com merge próprio e o `/healthz` conferido:**
- fatia 1, `08f4154` (Live 17/10 16:32): dois leitores; a tela reconhece o formato gravado em
  `itens_json` (lista = formato 1; objeto com `"formato": 2` = veredito), sem migração;
- fatia 2, `0955295` (16:43): o motor do veredito, desligado;
- fatia 3, `e2bf48f` (cinco correções do Alexandre nos pedidos, lidos antes da virada) →
  `16e6823` (leitor do veredito) → `ceee011` (a virada, Live 17:27). A virada foi separada do
  leitor depois de o Claude notar que, no mesmo commit, desfazer a virada apagaria da tela as
  leituras já gravadas no formato novo;
- fatia 4, `3f146f7` (a mergear): sai a geração do formato 1 (forte, falta e melhorar; limite de
  três; vaga e promoção de forte; regra de coerência; chamada única; resumo; `AVALIADOR_MODO`).
  As leituras gravadas no formato 1 continuam abrindo, com o aviso de formato anterior. Tela
  conferida igual byte a byte antes e depois.

**Medição 1: v20 (seis chamadas), critério escrito antes.** Três peças: o `keynote.pdf`, o site
e2carbon.com.br e uma proposta comercial real de doze páginas.

| | keynote | site | proposta |
|---|---|---|---|
| Citação não encontrada | 0 | 0 | 0 |
| Lastro nomeia o pilar calculado | sim | sim | sim |
| Achado repetindo um veredito | 1 | 0 | 2 |
| Placar (Sim · Parcial · Não) | 0 · 5 · 7 | 0 · 2 · 10 | 0 · 2 · 10 |
| Custo | US$ 0,0968 | US$ 0,1068 | US$ 0,1434 |

O alerta "veredito Não com trecho achado na peça", posto pelo Claude sem ninguém pedir,
disparou duas vezes na proposta e as duas eram reais (Não no P2 e no P3 com o próprio texto
citando a peça). Achado repetindo veredito em duas das três leituras: pelo critério, a etapa dos
achados muda de lugar. **Leitura humana de referência:** o site foi lido à mão antes, fora da
ferramenta; ela serviu para calibrar a forma (um Sim no D1, "deveria ter" curto e concreto,
achados que não cabem em subpilar) e **não** está no repositório (nomeia e critica uma empresa
real), nem entrou trecho dela em pedido (exemplo vívido vira molde).

**v21 (`37bbb3d`, `5e1815c`, `c38357c`, `145d7a9`, Live 17/10 18:53).** Sete correções:
(1) achados e contradições numa etapa depois dos quatro pilares, com os doze na mão e proibição
escrita de repetir ou desdizer veredito, de seis para sete chamadas; (2) Sim = "o leitor consegue
agir com o que está escrito, mesmo que haja um próximo passo" (era "bem feito"); (3) se existe
qualquer texto sobre o assunto, o pior veredito é Parcial; (4) o texto do Lastro nomeia o que está
aberto na base desta peça e não repete a escada; (5) posições vagas só com o nome, uma linha
cada; (6) sai a lista "ordem das recomendações"; (7) a página da web lê o rodapé, numa seção
própria (exceção deliberada ao "extração fica como está"; +129 e +182 caracteres medidos, cerca
de 9%). Mais o "deveria ter" numa frase curta e concreta. **Para o registro:** as correções 2 e
3 têm a mesma causa: as definições escritas pelo Claude deixaram o modelo descer um degrau em
tudo.

**Medição 2: v21, mesmas três peças, critério escrito antes.**
- **Passou:** zero alerta "Não com trecho achado" nas três. Parcial subiu e Não caiu nas três:
  keynote de 0 · 5 · 7 para 0 · 6 · 6; site de 0 · 2 · 10 para 0 · 3 · 9; proposta de 0 · 2 · 10
  para 0 · 4 · 8.
- **Passou:** os três textos do Lastro são diferentes e cada um nomeia algo daquela peça; nenhum
  recita a escada.
- **Passou, fora do critério:** o rodapé. O D1 do site saiu de Não para Parcial citando o rodapé
  com e-mail e dois telefones; a cobertura passou a dizer "9 seções, com o rodapé".
- **Falhou:** zero Sim nas três, de novo. A definição nova de Sim não mudou o resultado.
- **Falhou:** três achados repetindo veredito nas três leituras, contra o limite de um. Antes da
  mudança também eram três. **A sétima chamada não entregou o que foi criada para entregar:**
  mover os achados para depois dos doze, com proibição escrita de repetir, não reduziu a
  repetição.

**Decisão (Alexandre e Dener, 17/10):** a frente fecha sem nova rodada de texto de pedido. Nos dois
pontos que falharam, o que se tentou foi instrução escrita, e instrução escrita não moveu nenhum
dos dois; é a terceira vez na semana (antes: forte × falta, três tentativas medidas). A questão
do Sim vai para o método, com leitura humana de peça como base de comparação. Não se mexe na
definição de Sim nem na proibição de repetir até haver a segunda leitura humana. Ficam como
estão: o alerta "Não com trecho achado" (conferência barata, pegou dois casos reais) e a sétima
chamada (desfazer mexe mais do que ganha). As leituras de medição não são apagadas.

**Custo.** Formato 1, dez leituras do keynote: média US$ 0,1154 (R$ 0,67). v20: US$ 0,0968 a
0,1434, abaixo da estimativa nas três. A estimativa do Claude antes da recalibragem (R$ 0,86 a
1,21) estava acima de todas as onze leituras medidas: supunha saída 50% maior que a real.

**Aberto:** o Sim (método, com leitura humana); a repetição achado × veredito (mesmo caminho);
navegar o site e ler imagem (frente futura: a contradição que depende de seguir link ou comparar
legenda com logotipo só foi achada por humano navegando); a frente de "dizer o que ninguém falou"
nas manifestações, que não foi aberta.

### 4.68 Avaliador: o balizador de marcas (18 a 21/out · só admin)

**Por quê.** Depois de §4.67, a mesma peça com o mesmo texto (hash do texto extraído igual nas
leituras 19 a 23) dava vereditos diferentes a cada leitura: o ruído era do modelo, concentrado na
fronteira Parcial × Não e nos subpilares interpretativos. Antes do balizador, duas versões:
**v23** (`0b844ab`), as etapas que julgam em temperatura 0; **v24** (`c9a624d`), a data de hoje no
pedido dos achados. **Decisão do Alexandre e do Dener (18/10):** a ferramenta para de dar veredito.

**A forma (formato 3).** Cada subpilar vira a lista de marcas do capítulo 17 do Manual ("Marcas de
leitura de documento"): perguntas de presença que a peça responde com um trecho ou não responde.
87 marcas (83 nos doze subpilares e 4 no bloco "O que dá para conferir na peça"); 7 só se esperam em
peça feita para um cliente com nome e, em peça sem cliente com nome, vão para um grupo à parte,
conferidas do mesmo jeito. Sem Sim/Parcial/Não, placar, contagem, percentual nem ordem entre
subpilares. Cinco chamadas: uma por pilar em temperatura 0 (a quarta leva o bloco C) e uma para
achados e contradições. **Regras do pedido:** cada marca respondida sozinha; um mesmo trecho pode
responder a várias marcas; resposta parcial a uma marca de duas partes conta como "está", com o
trecho da parte achada. **Código, não modelo:** toda marca respondida uma vez, "está" sem trecho e
"não está" com trecho são recusados (nova tentativa), e a tela só mostra "está" com o trecho achado
na peça; senão, "a leitura diz que está, mas o trecho não foi achado: confira".

**Fatias (cada uma com merge próprio e `/healthz` conferido):** Manual v11 (`521e65d`); fatia 1,
as marcas como dado da régua (`9553322`); fatia 2, a pergunta "feita para um cliente com nome?"
no formulário (coluna `cliente_nomeado`) e a tela do formato 3 (`d6a9c7c`); fatia 3a, o motor
(`03a0d59`); fatia 3b, a virada (`2e27cae`, Live 19/10, `avaliador-v25-marcas`). A fatia 4
(limpeza do veredito e da especificação) está pendente.

**Medição de estabilidade (19 a 21/10), só no site da Loyall, cinco páginas.** A referência à mão
das 87 marcas não foi feita (decisão do Alexandre); no lugar, âncoras e conferência humana.
- Três leituras de 19/10: #24 (15:29), #25 (20:01), #26 (20:04), US$ 0,1740, 0,1692 e 0,1333
  (R$ 1,01, 0,98 e 0,77). Oito marcas mudaram: P1.07, P1.11, P2.03, Pa1.06, Pa2.01, Pa3.03,
  A3.04 e C.01.
- **Conferência humana (Alexandre e Dener, 20 e 21/10):** as 74 marcas iguais nas três, menos as
  exceções, lidas uma a uma com o trecho: **74 certas** (39 "está", 35 "não está"). Nenhuma
  esticada estável, nenhum vazio errado, nesta peça.
- **Seis âncoras** (P1.01, D1.01, Pa2.02, Pa2.08 "está"; D1.04, D1.05 "não está"): certas nas treze
  leituras do período.
- **Teste de reescrita (21/10):** script no shell do Render, régua em memória com os textos novos,
  entrada = o texto guardado da #24, nada gravado no banco. Cinco leituras com o texto novo
  (US$ 0,7179, R$ 4,16) e cinco de controle com o texto do ar (R$ 4,10): **R$ 8,26 fora do teto
  mensal do app**. Âncoras 6 de 6 nos dois braços. No gabarito de 72 marcas, mudaram três no braço
  novo (P3.02, A2.07, A2.08) e três no controle (P2.02, P2.04, A2.08), marcas diferentes a cada
  rodada: ruído, não efeito da reescrita. Estabilidade das 76 não interpretativas, média dos trios:
  96,1% no controle, 95,7% no novo. Das reescritas, a C.01 é a única com efeito demonstrado
  (balançou no controle, firme no novo); cinco já eram estáveis; a Pa3.03 não firmou.
- **Decisão:** adotam-se seis textos (P1.11, P3.04, Pa1.06, Pa2.01, C.01 e C.02, a C.01 e a C.02
  sem o "quando cita") no **Manual v12**; a Pa3.03 fica com o texto do ar e passa a
  interpretativa (a lista de interpretativas, agora 12, vive só nos scripts de medição, não no
  código). O porteiro de uma reescrita passa a ser: âncoras certas, a marca reescrita igual em
  todas as leituras e nenhuma marca do gabarito mudando (se mudar na chamada D, é ruído; se mudar
  noutra chamada, roda o braço de controle). Os 95% saem do papel de meta e ficam como registro. A
  proposta "o pilar mais vazio é o mesmo em todas" foi recusada: nesta peça passaria de qualquer
  jeito (Disponibilidade com 1 marca de 18) e devolvia o percentual que a tela tirou em 18/10.

**v26 (21/10, `feat/avaliador-v12-conferidor`, a mergear).** Mesmo pedido; duas mudanças:
- a régua lê o **Manual v12** (`d886386`); o v12 difere do v11 só nos seis textos;
- **o conferidor de citação aceita duas costuras do modelo**, sempre com toda palavra da peça:
  pontuação de junção onde a peça tem quebra de linha (título de bloco emendado ao texto de
  baixo) e pedaços literais da mesma seção, na ordem, juntados por reticências. A tela mostra o
  trecho como está na peça (" […] " entre os pedaços); o que o modelo escreveu fica gravado em
  `trecho_citado`. Medido antes: 919 citações nas treze leituras, 58 recusadas (6,3%), das quais
  37 eram emenda e 10 elisão (`cc9430e`).

**Para o registro (erro do Claude):** a constante do hash do site, `3576b4d53c11`, foi copiada da
coluna errada de uma consulta de 17/10: é o hash do **texto extraído**, não o `conteudo_hash`
(este é dos bytes brutos do HTML e mudou de `a17406dee0b8` para `8e311f5ca904` entre 17 e 19/10).
O script parou antes de gastar, como devia. Trava em §7.

**Aberto:** fatia 4 (limpeza do código do veredito; formato da versão da régua e a saída nova na
especificação e no descritivo do Explorar); as citações recusadas que não são emenda nem elisão (a
C.01 citando uma lista da seção 33; a A1.04 pondo só o número "33" no trecho); uma segunda peça
fixa (proposta ou deck da própria Loyall) para as manutenções de texto; ler os links da página
enviada, sem navegar sozinho.

### 4.69 Avaliador: leitura de prospect mora na conta interna "Loyall: prospects" (22/out · só admin)

**O sintoma.** O Word do parecer da leitura nº 32 (site da E2Carbon, prospect) saiu com o título
"Parecer PDPA: Grupo Carbel". O título usava o nome da empresa da CONTA em que a leitura foi feita
no app, e a E2Carbon tinha sido lida dentro da conta do Grupo Carbel (conta 5), um cliente. Além de
ser o documento errado na cara do leitor, expunha a um prospect o nome de outra empresa. O teste
antigo do Word exigia o nome da conta no título: o defeito estava cimentado num teste.
Conserto em código (`c976722`, Live 22/10 20:59): o parecer tem o campo **"empresa da peça"**,
escrito pela pessoa, sem nada pré-preenchido; o Word não sai com ele em branco; o teste passou a
exigir que o nome da conta não apareça no documento. A descrição da peça **não** vai para o
título: é anotação interna. O modelo nunca recebeu o nome da conta (só a descrição).

**A causa.** O Avaliador só existe dentro de uma conta de cliente, e prospect não tem conta: não
havia lugar para a leitura de prospect morar. O título errado foi sintoma. Ficar na conta errada
também punha o custo no teto mensal da conta errada e deixava a leitura exposta à rotina de zerar
cliente (`scripts/zerar_cliente.py` apaga as leituras do Avaliador da conta). As correções à mão e
o parecer **não** eram problema: pertencem à leitura (por `analise_id`), não à conta.

**A regra (decisão de 22/10).** Leitura de **prospect** vai para a conta interna **"Loyall:
prospects"** (conta 28). Leitura de **cliente** continua na conta do cliente. O teto mensal passa a
separar o que a Loyall gasta prospectando do que gasta dentro de cliente. A regra é de operação: o
código não impede ler um prospect dentro da conta de um cliente (um lembrete no formulário de
nova leitura fica como possibilidade, não feito).

#### 4.69.1 A correção de dado — exceção declarada da §16 do `CLAUDE.md`
Conserto de dado real em produção, **não fabricação**. Registro obrigatório:

- **Objeto:** `avaliador_analises` id 32 (site da E2Carbon, seis páginas, 22/10).
- **Comando:** script fora do repositório (`mover_32.py`, shell do Render), modos `conferir` e
  `gravar`: muda só `empresa_id` da leitura 32; compara todas as colunas da leitura antes e depois
  e para se mudar qualquer outra.
- **Antes:** `empresa_id = 5` (Grupo Carbel, cliente). **Depois:** `empresa_id = 28` ("Loyall:
  prospects"), só o `empresa_id` alterado. Saída do `gravar` (22/10):
  ```
  #32 pronta | descrição: 'Website da E2Carbon empresa que trata do crédito de carbono'
  antes:  conta 5 'Grupo Carbel'
  depois: conta 28 'Loyall: prospects'
  custo da leitura US$ 0.1409 | itens 0e871b413613e024 | texto 611e21a562496fc4
  correções: 8 | parecer: 1 (ficam na leitura, não mudam)
  campos alterados na #32: ['empresa_id']

  GRAVADO: a #32 está em 'Loyall: prospects'.
  ```
- **Arrasto:** as correções à mão e o parecer da #32 seguem a leitura, sem mudar; o custo da
  leitura e o do rascunho do parecer passam a contar no teto mensal da conta 28 (o gasto do mês
  soma pela conta da leitura).
- **Motivo:** o de cima. A conta 28 foi criada pela tela, para este fim.

---

### 4.70 Avaliador: "Por que isso custa" no subpilar vazio do parecer (23/out · só admin)

**O que é.** A biblioteca de frases que o Alexandre escreveu em 11/10: por subpilar, por que a
ausência custa dinheiro. Ela foi podada pelo teste de viagem e ligada às marcas em 23/10. A fonte
é um `.md` fora do repositório (`~/Documents/PDPA-pareceres/biblioteca-podada.md`). O extrato
versionado é `src/avaliador/dados/biblioteca_frases.json`, gerado por `scripts/extrair_biblioteca.py`.
Tem 97 frases: 73 vão ao Word, 20 só na tela (sem uso por enquanto), 4 só com cliente nomeado; as
2 cortadas ficam só no `.md`. Em produção desde `7e90c94` (Live 23/10 18:13).

**A regra (decisão de 23/10).**
- Só em subpilar **vazio**: nenhuma marca "está" na tela já corrigida. Frase que pressupõe que a
  peça diga algo ("há canal, não há horário") é estado "só na tela" e nunca vai ao Word.
- Até três por subpilar vazio. Antes eram três no documento inteiro; mudou de propósito, porque
  são os blocos sem citação nenhuma.
- Entram as frases do estado WORD; as de cliente nomeado, só em peça com cliente nomeado. Frase
  com lista de marcas só sai ao lado de ausência de uma delas.
- No bloco: o que a peça diz, o que não diz, **"Por que isso custa"** (título próprio, como as
  outras três partes), o achado. A tela mostra só as sorteadas, no mesmo lugar.
- O rascunho do modelo **não** recebe as frases: o achado tem de dizer o que as listas não
  dizem, e com as frases à vista o modelo as repetiria.
- Código de marca, de subpilar e nome de pilar nunca no texto; a validação ao carregar confere
  (código, travessão, texto repetido, marca do "serve a" existente no Manual, ao menos três
  frases por subpilar em peça sem cliente nomeado).

**O sorteio é calculado, não gravado (decisão de 23/10).** É função do número da leitura e do
código do subpilar: a mesma leitura dá sempre as mesmas frases, na tela e no Word. **Consequência
aceita:** editar o texto de uma frase muda o Word de toda leitura que a sorteou, inclusive antiga.
Incluir ou tirar frase de um subpilar muda o sorteio de todas as leituras naquele subpilar.

**Medido.** Subpilares vazios nas leituras prontas (shell do Render, 23/10, tela corrigida;
critério: nenhuma marca "está"; "sem conferência" não conta): #24 a #27 dois cada; #28 dois; #29
três; #30 quatro; #31 dois; #32 três; #33 quatro. Bateu com a conta do Alexandre (Fibrav 4,
E2Carbon 3, Localiza 2). Prévia dos blocos no ar antes do merge: 2 na #31, 3 na #32, 4 na #33.

**Erro de texto que a validação não pega.** Três frases do Word pressupunham venda formal ou
cliente nomeado e não viajavam para site: Pa1.7 ("este cliente"), Pa2.7 ("assinatura"), A3.1
("próximo contrato"). Foram trocadas pelo Alexandre em 23/10 (`7e90c94`). A validação confere
estrutura, não sentido: frase nova passa pela leitura humana.

---

### 4.71 Avaliador: o trecho cortado sai no parecer com a frase inteira (23/out · só admin)

**O defeito.** O modelo cita pedaço de frase, e o Word imprimia o pedaço. Na Fibrav (#33), seis
trechos começavam em minúscula no meio da frase ("a dureza Barcol", "realizamos ensaios que
confirmam cura"); o do ASME parava em "testes". Trecho cortado também leva o rascunho do modelo a
completar por conta própria (a "cidade" inventada na #31).

**Primeira regra, rejeitada na prévia: a linha inteira** (`6459632`). Quando o trecho começava no
meio de uma linha da peça, o Word imprimia a linha. A prévia nas #31, #32 e #33 (16 trechos
mudavam) mostrou três defeitos: puxou frase sem relação (#31, Eficácia Operacional abriu com a
definição do produto mensal), inflou citação (#32, bloco de seis frases e umas 400 letras com
argumento de venda) e pôs "…" onde nada faltava (sete trechos da Fibrav). Lição: "começa no meio da
linha" é posição; o defeito é de sentido.

**A regra no ar: a frase inteira** (`23efe36`, Live 23/10 19:48). Na validação do Alexandre (48
trechos das #32 e #33, 14 que não se sustentam sozinhos), sete se resolvem por regra:
- trecho que começa no meio de uma frase completa para trás até o fim da frase anterior; trecho
  que termina no meio dela, para a frente até o fim da frase;
- nunca passa da linha da peça (no PDF, o parágrafo; em tabela, a célula). Dois-pontos no fim da
  linha com o resto embaixo não é completado;
- "…" só quando a frase completada passa de 500 caracteres, e só do lado cortado;
- ponto de abreviação ("Sr.", "Ltda."), decimal e ponto seguido de minúscula não fecham frase;
- sem o texto da peça guardado, sai o trecho como foi citado;
- a seleção compara o texto impresso (dois trechos da mesma frase saem uma vez);
- a tela continua mostrando o trecho citado; o Word e o rascunho do modelo levam a frase inteira;
  a base do rascunho continua sobre os trechos citados (os rascunhos já conferidos não voltam a
  pedir conferência).

**Medido na prévia (shell do Render, 23/10):** 8 trechos mudam nas três peças, contra 16 da regra
da linha; nenhum traz frase de fora; a E2Carbon (#32) não muda nada. Cinco melhoram claramente
(ASME, Barcol, inspeção visual, Reparos, Consistência); dois ganham conector que aponta para trás
("Nesse sentido,", "Ademais,"), aceitos pelo Alexandre: tirar o conector seria editar o texto do
cliente. O Word de todas as peças muda, inclusive o da #31.

**O que esta regra NÃO resolve.** Os outros sete dos 14 são julgamento, não regra: fila de nomes
sem frase, rótulo ("Veículo: JORNAL DA EPTV", "enviar mensagem"), nome e cargo soltos, frase que
retoma algo de fora ("Essa mudança impõe desafios"). E o caso da Localiza (#31), "Se for diferente
da que você abriu": o trecho começa no começo da frase, e o "da que" retoma o "agência" da frase
anterior. A regra não muda nada nele: o trecho começa no começo da frase e termina em ponto
(corrigido em 24/10; a primeira redação dizia que ele era completado para a frente, e a oitava
mudança da prévia era outra, "Após 30 dias —" na Mutualidade da #31, que fica). **Ele continua
esperando a checagem com modelo**
(frente desenhada em 23/10, não aberta: uma chamada por parecer perguntando se cada trecho se
sustenta sozinho, estimada em R$ 0,12 a R$ 0,29; antes de ligar, um gabarito com a leitura do
Alexandre; decisão pendente sobre travar o Word até a checagem).

### 4.72 Avaliador: verificação do trecho que vai sozinho para o parecer (24/out · só admin · `b6985df`)

**A regra decidida pelo Alexandre (24/10), com seis casos reais na mão.** Antes do Word e antes
da seleção de até quatro: cada trecho (o IMPRESSO, já com a frase inteira da §4.71) passa, é
completado com a frase vizinha, ou sai. Trecho excluído que era o único da marca faz a marca cair
para "não está" (saída A: nada se afirma sem trecho; a pessoa devolve pela correção). A tela mostra
o excluído com etiqueta discreta, sem pendência. As peças de medição (24, 25, 26, 28, 31) ficam
isentas: são linha de base, não entrega. Roda sozinha no fim de leitura nova; na leitura antiga e no
trecho vindo de correção, ao gerar o Word, com o custo dito no botão. (Depois do primeiro gabarito
a completação saiu, e "ao gerar o Word" virou o botão "Verificar N trechos": ver "Escopo cortado" e
"Como ficou no app".)

**Primeiro gabarito: NÃO PASSOU** (branch `feat/avaliador-trecho-sozinho`, `693e7bb`; shell do
Render, 24/10; R$ 0,61). Gabarito à mão do Alexandre, com as vizinhas reais (`vizinhas.py`): 49
textos distintos no Word das #31 (28) e #32 (21); 41 passam, 1 completa para trás ("Se for
diferente…", com a frase da agência), 7 excluem. Critério fixado antes: nenhum dos que passam
tocado, todos os outros acertados, no máximo 2 mudando entre três rodadas (temperatura 0).
- 5 dos 41 tocados nas três rodadas. Quatro eram contatos (central 24h, endereço da sede, suporte
  pós-venda, e-mail e telefones da #32), excluídos como "rótulo" porque o exemplo do prompt dizia
  que "Telefone: 0800…" era rótulo. **Erro de autoria do Code**: o exemplo era inventado e contrariava
  o gabarito. Se tivesse subido, D1.04, D1.07 e D2.02 da #31 cairiam para "não está": falta
  fabricada pelo próprio conserto. O quinto ("Se ultrapassar o limite contratado…") foi completado
  para trás sem precisar.
- "Essa mudança impõe desafios…" passou nas três; "Pra quem fica com o carro por mais de 29 dias."
  oscilou; "Se for diferente…" oscilou (exclui, exclui, anterior).
- Antes da rodada, duas correções do prompt: "anterior" só quando a frase de antes É o antecedente
  (completar com a frase que só está antes fabrica antecedente falso, e falso é pior que
  incompleto: na #32, "Essa mudança" juntada ao prazo das pequenas empresas); e as expressões de
  exemplo da primeira versão eram tiradas dos próprios casos do gabarito ("essa mudança", "a que"),
  o que invalidaria a medição. Um teste passou a barrar expressões dos casos no prompt.

**Escopo cortado, decisão do Alexandre: v1 só com três exclusões.** Navegação (rótulo de link,
botão ou cartão que só nomeia e elogia; rótulo de campo cujo valor é só um nome, como "Veículo:
X"), lista de nomes sem frase, e trecho que termina em dois-pontos sem o que anuncia. Dado que o
leitor usa (telefone, e-mail, endereço) passa. Completar (para trás e para a frente) saiu do prompt,
do validador e da junção: para a frente não tinha nenhum caso medido; para trás oscilou. O
julgamento "se entende sozinho" saiu.

**Segundo gabarito, v1: PASSOU** (`62cbe9c`; R$ 0,70). Os 5 excluem nas três rodadas (#31: "Portal
do Cliente…", "Envie sua mensagem…"; #32: "Veja como…:", a lista de produtores, "Veículo: JORNAL DA
EPTV…"); os 44 passam nas três; 1 trecho mudou só o tipo (lista/navegação), com a decisão igual.
**Ressalva, nas palavras aceitas pelo Alexandre:** o acerto foi medido nos mesmos 49 trechos que
motivaram o corte de escopo; então o que está verificado é o comportamento nesses 49, e em peça
nova nada foi medido.

**O que a v1 não resolve.** Conserta cinco dos oito trechos ruins das duas peças. Os três que sobram
são a família da frase que aponta para fora de si ("Essa mudança…", "Se for diferente da que…",
"Pra quem fica…"), que foi o que deu origem a esta frente; vão ao Word como antes.

**Como ficou no app** (`b6985df`, migração aditiva `d7a3c5e9f1b2`):
- grava em `avaliador_pareceres` (`verificacao_json` por trecho impresso, `verificacao_custo_usd`,
  `verificacao_em`); o custo entra no teto mensal pela data, como o rascunho, e o cabeçalho da
  tela mostra "+ verificação dos trechos US$ …"; apagar a leitura limpa as decisões (guardam texto
  da peça), o custo fica;
- roda sozinha no fim de toda leitura nova; se falhar (teto, resposta recusada), a leitura fica
  pronta e o trecho fica pendente: o Word e o rascunho esperam, e o botão "Verificar N trechos"
  diz o custo máximo antes. O mesmo botão serve à leitura antiga e ao trecho que veio de correção
  (verificado sozinho);
- a tela mostra o trecho excluído com o que ele é, uma etiqueta por motivo (texto do Alexandre):
  "não entra no Word: é botão ou menu do site", "… é lista de nomes, sem frase", "… anuncia uma
  coisa que não vem", e "devolver ao Word" ao lado;
- marca que fica sem trecho vira "não está" para a tela, o Word, a frente, o "por que custa" e o
  rascunho (todos leem o mesmo estado); a regra olha todos os trechos da marca na tela, não só os
  do Word;
- as peças de medição (24, 25, 26, 28, 31) não são verificadas e o Word delas sai como antes.

**A medida de uso.** Devolver ao Word grava uma correção do tipo `devolucao` em
`avaliador_correcoes` (quem, quando; desfazer marca `desfeita_em`). Quantas exclusões as pessoas
desfazem é o número que vai dizer se a regra serve no mundo:
`SELECT count(*) FROM avaliador_correcoes WHERE tipo = 'devolucao' AND desfeita_em IS NULL`.

**O ponto cego, registrado.** A prévia não lista os trechos que passaram, então não há como saber
se algum deveria ter saído. E a medida pelo botão de devolver só pega o erro de uma direção, o
trecho tirado à toa. O trecho que deveria ter saído e ficou só aparece se uma pessoa ler o Word e
estranhar. Não é piora em relação a antes, mas é um ponto cego que fica.

**Prévia com dado real** (shell do Render, 24/10, R$ 0,49; todos os trechos da tela, não só os do
Word). #32: 8 de 35 textos saem, nenhuma marca cai: os três do gabarito e mais cinco "Veículo: …"
da seção "E2Carbon na Mídia" que estavam só na tela. #33 (Fibrav): 3 de 38 saem: "Escreva sua
mensagem!" e "enviar mensagem" (botões do formulário) e "Escreva sua mensagem! Responderemos o mais
breve possível!", e com ele a Pa3.03 cai para "não está".

**Pa3.03 da #33: deixa cair** (decisão do Alexandre). A marca pergunta se existe canal depois da
venda; o que respondia por ela era o formulário de contato do site, o mesmo que qualquer visitante
usa antes de comprar, e ele não diz quem atende, nem quando, nem que serve a quem já é cliente. A
resposta antiga estava errada: a regra conserta, não fabrica; a ausência já existia, escondida
atrás de um botão. "Responderemos o mais breve possível" é a promessa vaga já catalogada como
classe de erro em 21/10: não dá ao leitor nada com que agir. **Mas o acerto foi por motivo
errado**: o modelo leu o conjunto como formulário e não viu a promessa dentro. A próxima peça com
uma promessa vaga grudada num botão pode cair do mesmo jeito sem que a promessa seja boa.

**Os "Veículo: …" e a prova de imprensa.** Se a imprensa fosse a única prova do reconhecimento de
terceiro, a marca cairia, e isso está certo: nada se afirma sem trecho citável, e uma lista de nomes
de veículos não dá frase para citar (não diz o que a imprensa disse, nem quando, nem sobre o quê).
A peça que quer provar reconhecimento precisa escrever uma frase sobre isso; se só empilha nomes e
logotipos, a ausência é dela. A pessoa tem o botão de devolver se julgar diferente num caso
concreto. Na #32 a A1.02 não cai porque tem o trecho da parceria com o Sicredi. Este caso vai
acontecer.

**Achado lateral, a premissa que não se confirmou.** "Rótulo de link, que já estava fora" não
estava fora em lugar nenhum do código: era classe de erro identificada e nunca consertada. Entra na
v1 como navegação. Na #31 o "Portal da privacidade" da P2.08 não está no Word de hoje (inferido:
recusado pelas correções; não conferido).

**Achado lateral, a leitura de site.** O "nada" depois de "Veja como…:" na #32 não é cartão
descartado: o extrator de site faz uma "página" por seção (título h1-h6), e os dez cartões estão na
seção seguinte, "Conheça nossas soluções:", lidos e citados na tela. Conferido no texto guardado
(`busca_texto.py`, 24/10): os dez cartões estão na seção 10, "Conheça nossas soluções:", da página
/produtos-e-servicos/, com o texto completo; há uma linha solta "U" entre o quarto e o quinto
cartão (provável nome de ícone que escapou como texto; não passa no tamanho mínimo de trecho). A
vizinha não atravessa seção. Ficou à vista que o extrator descarta sem aviso o que está em nav, form, button, dialog,
iframe, svg, canvas, papel de navegação, escondido, e, quando há `<main>`, o que fica fora dele.
Script de auditoria (`descartes_site.py`, fora do repositório, sem modelo e sem custo) rodado em
24/10, 19h12, nas leituras 31, 32, 33 e 24: descartado Loyall 3%, Localiza 7%, E2Carbon 6%, Fibrav
62%. Os 62% da Fibrav são uma barra de menu de 8.152 caracteres repetida em seis páginas (96% do
descarte dela); dentro dela estão o telefone e o endereço, que entraram pelo rodapé assim mesmo.
Nenhuma ausência fabricada nas quatro peças. **Decisão do Alexandre: o dado de contato dentro do
menu fica fora e o extrator não muda. Risco conhecido e aceito, não conserto pendente**: num site
em que o contato só esteja no menu, sem repetir no rodapé, as marcas de canal podem sair "não está".

### 4.73 Avaliador: o lote de oito marcas, uma rodada (24/out · só admin · Manual v15, branch `feat/lote-marcas-2410`)

**Desenho, decidido antes.** Uma rodada só: o que passar entra, o que não passar é descartado e não
volta, sem segunda tentativa e sem ajuste de redação depois do resultado. Portão nas #24 (site da
Loyall) e #31 (site da Localiza), pelo texto guardado, régua montada em memória: 5 leituras com os
textos novos e 5 de controle em cada peça (20 leituras; R$ 16,12, fora do teto do app; 41 min).
Gabarito escrito pelo Alexandre antes de rodar (16 respostas, 6 "está"), com âncoras literais da
peça. Critério: entra a marca que, nas duas peças, ficar com o mesmo estado nas 5 leituras novas e
bater com o gabarito (o estado; quando "está", em cada leitura um trecho conferido com âncora, e
nada do que o gabarito proíbe). Antes de rodar, três textos ajustados pelo Alexandre (P2.01 sem "fim
do prazo"; P2.04 "devolve em dinheiro"; C.04 "no próprio trabalho") e quatro respostas do gabarito
corrigidas (#24 A3.04 e Pa3.01 para "não está"; #31 P2.01 com a segunda âncora; a âncora da Pa1.06
transcrita errada).

**Entram quatro** (Manual v15, `acfff66`):
- **P2.04** "Diz o que a empresa devolve em dinheiro, refaz ou desconta se não cumprir o que
  prometeu?": "está" na #24 (a cobrança que não acontece), "não está" na #31, nas cinco.
- **Pa1.06** "Diz quais problemas a empresa que vai ler esta peça está vivendo?" (nome curto
  "problemas que o cliente vive"): "está" na #24 com os trechos do leitor e sem o caso de outro
  cliente; "não está" na #31.
- **Pa3.01** "Diz o que a empresa faz pelo cliente depois que o contrato acaba?" (nome curto
  "depois do contrato") e **Pa3.02** "Diz por quanto tempo depois do fim do contrato a empresa
  continua disponível?": **entram pela metade.** O gabarito delas é "não está" nas duas peças:
  provaram que pararam de errar, não que acertam quando a peça tem. Falta uma peça que responda.
- Biblioteca: Pa1.4 e Pa3.2 trocam o ponteiro; a Pa3.2 passa a "Silêncio depois que o contrato acaba
  é lido como …".

**Saem quatro, que não voltam** (ficam com o texto e o nome do v14):
- **P2.01**: "está" estável na #24 ("Seis entregáveis, ao final da terceira semana", "sessão
  executiva · entrega dos anexos"), contra "não está" no gabarito; instável na #31 (4 de 5).
- **Pa2.02**: na #31 uma leitura citou "Aluguel até 50% mais barato…" e outra o programa de
  fidelidade ("A cada R$5,00 pagos…"). **Não é problema de redação**: é a terceira redação que falha
  do mesmo jeito, a fidelidade entrando como formação de preço. Conclusão escrita pelo Alexandre
  antes: pergunta de presença não dá conta; a marca precisa ser partida em duas. Quem pegar isso
  depois não tenta uma quarta redação.
- **A3.04**: "está" estável na #24, contra "não está" no gabarito. **Erro de gabarito, do
  Alexandre, não da marca**: o Code apontou que a justificativa era mais frouxa que a pergunta, o
  esperado foi mudado para "não está", e a rodada mostrou uma leitura citando um trecho por oferta
  ("Compra a diretoria comercial. Ocupa o orçamento de…"), que é dizer para quem cada uma serve. O
  gabarito original estava certo e foi afrouxado. Pela regra não volta, e a regra está certa: existe
  para não desfazer decisão depois de ver resultado.
- **C.04**: "está" estável na #24, de novo com "ERP, CRM, SCM e Analytics". O "pelo nome" não fechou
  a porta da categoria.

**O que fica registrado sem decidir:**
- **C.03 quebrou de novo** (na #31): texto novo 0 de 5 "está", controle 4 de 5. É mudança, não
  ruído; o script a classificou como ruído porque o controle divergiu uma vez (defeito do script:
  o próximo compara quantas leituras mudaram em cada braço). Roda na mesma chamada da C.04 e da
  A3.04, que saíram: o efeito não sobe.
- **Pa1.01 da #31: custo aceito de olhos abertos.** Com os textos novos caiu de "está" para "não
  está" em 4 de 5 (controle 5 de 5 "está"); a Pa1.04, em 1 de 5. As duas rodam na chamada da Pa1.06,
  que entra. O teste de vizinhança que responderia isso foi cortado de propósito; a prova que a
  Pa1.01 perde é um pedaço de frase sem sujeito ("Pra quem fica com o carro por mais de 29 dias."),
  e 4 de 5 é instabilidade, não tombo limpo. A rede é a correção na tela.
- Ruído que aparece também no controle (#31: P1.07, P2.08, P3.02, D1.03, D3.03, D3.05, Pa2.01); #24
  A3.02 em 1 de 5 e #31 Pa1.03 em 1 de 5.

**O raio de uma mudança é o pilar dela (achado no código, 24/10).** As cinco chamadas da leitura
são independentes: cada uma leva o Manual (capítulo 2), a peça e **só as marcas do seu pilar**
(`marcas.instrucao_etapa`); o bloco C vai na chamada do pilar A. Nenhuma chamada vê a resposta da
outra (a dos achados, a última, recebe as marcas conferidas, mas não muda resposta de marca). Então
mudar o texto de uma marca só pode mexer na resposta das marcas da mesma chamada. Isso explica o
resultado do lote sem hipótese: a C.03 caiu junto da A3.04 e da C.04 porque as três viajam na
mesma chamada; a Pa1.01 caiu na chamada da Pa1.06, Pa2.02, Pa3.01 e Pa3.02. Muda o desenho de
toda medição futura: o efeito colateral se procura no pilar da mudança, e a medição de uma marca
pode rodar só a chamada dela. Dois dias de especulação sobre vizinhança estavam respondidos no
código.

**A exceção da Pa2.02 (decisão do Alexandre, 24/10, registrada antes de rodar).** A regra de "o que
não passa não volta" foi suspensa uma vez, para a Pa2.02. O motivo: as três redações que falharam
tinham em comum a lista de alternativas ("por unidade, por hora, por volume ou fechado"), e nenhuma
delas tratou essa lista como a variável. O programa de fidelidade é literalmente uma regra por
unidade, então a lista era a porta. A quarta redação tira a lista inteira, o que é hipótese nova
sobre uma causa nomeada, não variação do mesmo enunciado. A exceção é invocável porque é
verificável: a causa proposta é constante nas três falhas, e o teste a derruba se estiver errada.
**Se esta falhar, a marca é partida em duas e não há quinta redação.** A regra existe para barrar o
"desta vez é diferente", e a única defesa legítima é nomear a diferença antes de rodar, de um jeito
que o teste possa desmentir.
- Texto: "Diz de que depende o valor que será cobrado?". O teste: o trecho determina quanto a
  empresa vai cobrar? "Será cobrado o valor dos quilômetros excedentes" determina; "A cada R$ 5,00
  pagos você ganha 1 ponto" não, determina o que o cliente ganha.
- Gabarito: #24 "está", âncoras "preço fechados" ou "cada unidade adicional"; #31 "está", âncoras
  "pacotes de km", "quilômetros excedentes", "período utilizado" ou "últimos 30 dias corridos";
  proibido "ganha 1 ponto" e "r$5,00 pagos". As duas últimas âncoras entraram porque, com a pergunta
  mais aberta, respondem de verdade ao que o leitor quer saber da própria conta: apertar o gabarito
  e a marca sair por ter acertado foi o que custou a A3.04.
- Desenho: só a chamada do pilar Pa, 5 com o texto novo e 5 de controle no v15, nas #24 e #31 (20
  chamadas, cerca de R$ 3, teto R$ 5). O controle de 24/10 foi no v14 e não serve: a Pa1.06, Pa3.01
  e Pa3.02 mudaram no v15, na mesma chamada. De graça: se a Pa1.01 cai com a Pa2.02 sozinha.

**Uma medição vale para exatamente a combinação medida, não para um subconjunto dela (achado de
24/10, à noite).** O portão do lote mediu quatro marcas do pilar Parceria juntas (Pa1.06, Pa3.01,
Pa3.02 e a Pa2.02 na redação com lista), na mesma chamada. Subiram três, sem a Pa2.02: a combinação
que foi para o ar (v15, 22:13) nunca tinha sido medida. A consequência apareceu na primeira medição
da chamada como ela está no ar (o braço de controle do portão da Pa2.02, mais abaixo): a Pa3.01 na
#24 dá "está" em 4 de 5, quando o gabarito diz "não está", e no portão do lote dava "não está" nas
5. **Regra que passa a valer: quando um lote é medido junto e só parte dele sobe, o que subiu precisa
de uma medição própria antes do merge; o raio é o pilar, então a medição é da chamada do pilar
inteira.** O erro é dos dois: o Code recomendou subir as quatro, o Alexandre aprovou, e o "raio é o
pilar" tinha acabado de ser escrito.

**O portão da Pa2.02: passou, e sobe no v16** (shell do Render, 24/10; só a chamada do pilar Pa,
5 com o texto novo e 5 de controle no v15, nas #24 e #31; R$ 3,35, 8 min). "Está" nas 5 nas duas
peças, sempre com âncora ("preço fechados", "cada unidade adicional"; "quilômetros excedentes",
"pacotes de km"), e a fidelidade não apareceu em nenhuma: a lista era a porta. O nome curto fica
("como forma o preço"); a Pa2.9 da biblioteca, que aponta para ele, não muda.

**O que o braço de controle mostrou (a chamada Pa como estava no ar, v15)**, lido pelo Alexandre no
bruto (`le_pa202.py`, sem custo), contra o gabarito do lote e a tela corrigida da #31:
- a vizinhança é real e pequena: dos 42 pares de marca e peça da chamada, 37 não se mexeram com a
  Pa2.02 nova; cinco mudaram, quase todas por uma leitura;
- Pa2.02: errada na #31 no v15, certa nas duas com a nova (ganho);
- Pa3.01 na #24: "está" em 4 de 5 no v15 (gabarito "não está"), 1 de 5 com a Pa2.02 nova (ganho
  grande, e repara o que subiu errado às 22:13). No v15 ela cita exatamente o trecho que citava com
  a pergunta antiga ("O parecer é fechado em si. Quem quiser seguir pode contratar a Leitura
  Contínua"): a reescrita dela não fechou essa porta; o que fechou em parte foi a vizinha. Não é
  revertida: com a Pa2.02 ao lado erra 1 de 5, a faixa que o Alexandre aceita (marca que balança, a
  pessoa corrige na tela); o que não se aceita é errar de forma consistente;
- Pa1.04 na #31: 4 de 5 no v15, 5 de 5 com a nova, a tela diz "está" (ganho);
- Pa2.01 na #31: 5 de 5 no v15, 4 de 5 com a nova, a tela diz "não está" (ganho pequeno);
- Pa2.05 na #31: 5 de 5 no v15, 2 de 5 com a nova, a tela diz "está" (perda). **Disputa de
  trecho**, propriedade do instrumento e não defeito de redação: ela e a Pa2.02 disputam "será
  cobrado o valor dos quilômetros excedentes"; com a pergunta nova o modelo entrega o trecho à
  Pa2.02, e a Pa2.05 passa a depender do outro trecho dela (o valor adicional por devolver em agência
  diferente), que acha em 2 de 5;
- Pa3.03 na #24: 5 de 5 no v15, 4 de 5 com a nova (a quinta das cinco que mudaram; se o "está" dela
  na #24 é certo, é uma segunda perda pequena, de uma leitura);
- Pa1.06 e Pa3.02 limpas no v15, batendo com o gabarito e estáveis nas duas peças: das três que
  subiram às 22:13, duas funcionam;
- Pa1.01 na #31: "está" em 5 de 5 no v15 e com a nova. A queda do portão do lote vinha da Pa2.02 com
  lista, que não subiu.

**Vizinhança: vira hábito, não frente.** Mexeu numa marca, roda a chamada do pilar dela antes do
merge (cerca de R$ 3 e oito minutos, as duas peças, 5 e 5). Não precisa de investigação própria.

**Consequência do merge, aceita antes.** Toda leitura antiga passa a ter pergunta reescrita nas
quatro marcas, e o Word dela pede leitura nova. O Word da #31 já foi baixado e **não tem volta**
(peça de medição, linha de base). Os da #32 e #33 foram baixados antes do merge. O v15 foi conferido
e aprovado pelo Alexandre.

**Merge antes da leitura nova da Localiza (terça, para São Lourenço na quarta), decisão do
Alexandre.** O Code propôs esperar a quarta, para o Word que vai ao cliente sair na régua conhecida;
a conta estava incompleta. A régua nova arrisca a Pa1.01 na Localiza, mas conserta três marcas na
mesma peça: com o texto de hoje a #31 respondia "está" na Pa3.01 (o portal do cliente, que existe
durante) e na Pa3.02 ("24h") nas 5 leituras de controle, e na P2.04 ("assistência 24h" como
reparação) em 3 de 5; com o texto novo, as três dão "não está" nas 5, a resposta certa. Três
consertos contra um risco, e o Word antigo da Localiza está salvo como reserva.

---

### 4.74 Teto 9,99 e piso de confiança na exibição; bucket "None" dos temas (09/nov · `f525c47`, `1f4a76c`)

**O que é.** Caminho A do teto (promotor sem detrator) sai "sem detrator" no lugar do 9,99; abaixo
do piso de confiança (`VOLUME_CONFIANCA_ALTA`) a faixa, boa ou ruim, vira "pouca base" — tela e
papel, inclusive radar de Governança (que imprimia "10,0"). Frase do topo do Painel, anomalias
(nomes oficiais no pacote, regras de vocabulário e de métrica) e textos do relatório (regra de
número no prompt) acompanham. Temas: o pipeline só lê verbatim classificado e o vínculo acompanha a
classificação atual (`src/temas/vinculos.py`). Só exibição no teto/piso: nenhuma conta, índice ou
hash muda. Detalhe e achados: `docs/ACHADOS_ORIGEM_IMPRESSO.md`.

#### 4.74.1 A correção de dado — exceção declarada da §16 do `CLAUDE.md`
Conserto de dado real em produção, **não fabricação**. Registro obrigatório:

- **Objeto:** três vínculos verbatim→tema (`verbatim_temas.bucket_chave`) da Carbel (empresa 5),
  agrupamento 32, criados em 08/11 18h46 com o verbatim ainda sem classificação.
- **Comando:** `flask --app wsgi temas-sincronizar-vinculos --empresa-id 5` (lista) e o mesmo com
  `--aplicar` (grava), Shell do Render, 09/11, depois do deploy de `f525c47`. Só os vínculos com
  "None" no bucket; reescreve o bucket com a classificação atual do verbatim; atualiza a linha, não
  apaga.
- **Antes → depois** (idênticos na prévia rodada antes do merge, na listagem e no `--aplicar`):
  ```
  vínculo 355599 · verbatim 68487 · 32:None:None → 32:D2:conversivel
  vínculo 355520 · verbatim 68511 · 32:None:None → 32:A2:detrator
  vínculo 355541 · verbatim 68517 · 32:None:None → 32:D2:promotor
  ```
- **Motivo:** o pipeline de temas leu esses verbatins antes da classificação; o "None" do Python
  virou texto no bucket e contava como subpilar e tipo no peso do cruzamento (o "atendimento" da
  Carbel com peso 54,9 em vez de ~27,3). Os 141 vínculos iguais das outras empresas não foram
  tocados — escopo de execução só na Carbel (decisão de 09/11).
- **Arrasto esperado:** na próxima cauda da Carbel, os cruzamentos são recalculados ($0) e as 2
  ações de venda com bucket alterado regeram sozinhas (pago, teto medido ~R$ 0,17).

### 4.75 Catálogo de rupturas — primeiro pedaço fechado, Carbel virada (29/nov · Live `c84f867`)

**O que é.** Os temas da Carbel deixam de ser rótulos livres: cada comentário é encaixado numa das
84 linhas fixas do catálogo (82 específicas + 2 genéricas, «Você foi mal atendido.» e «Você foi bem
atendido.», ambas em Pa1). Fonte do texto: `docs/catalogo-de-rupturas.md`; cópia que o código lê:
`src/temas/catalogo.py` (teste falha se divergirem). O código da linha é a identidade do tema e
nunca é reaproveitado. A lista é a mesma para toda empresa. Só a Carbel está ligada
(`empresas.temas_catalogo`); sem a flag, nada muda.

**SHAs (main, nesta ordem):** `ff8a48d` (doc, 84 linhas) → `c459ab4` (classificador v3.4) →
`77d55be` (fatia 1a: catálogo e encaixe, desligados) → `748abdf` + `2b58e37` (fatia 1b: virada) →
`2f162fb` (virada recalcula a série mensal) → `0e5110a` + `3c189d6` (vínculo conta só tema ativo)
→ `57caf6e` (fatia 1c: aba Temas e impressos) → `0b84cb3` → `5866a30` → `793ca74` (pé da genérica)
→ `af0d438` → `616746b` (subtítulos da seção 07) → `c84f867` (nome de tema não é cortado).
`c84f867` conferido no `/healthz` em 29/11.

**Tela e impresso (fatia 1c).** A aba Temas mostra, por posição e lado, todas as linhas do
catálogo, com número, % sobre as críticas (ou elogios) com texto da posição e 2 exemplos; zeradas no
fim. Rodapé de cada lado: genérica (só Pa1), sem assunto, não cabe, aguardando encaixe. Janela de 6
meses. Parecer ("a voz") e Pontual (seção 07) mostram as 5 linhas de maior volume de cada lado; a
genérica vai no pé, texto único nos dois PDFs:

> Na linha geral: N de BASE (P%) ficaram em "Você foi mal atendido". Contam na base e não entram na
> lista. (no Pontual: "na tabela"; o ponto final do texto da linha sai só na exibição)

Subtítulo da seção 07 do Pontual, sem "inteligência artificial" nem nome interno (decisão de 29/11):
com catálogo, "O que os clientes falam. Cada comentário foi colocado numa lista fixa de assuntos, a
mesma para qualquer empresa, separada entre o que quebrou e o que foi cumprido."; sem catálogo,
"O que os clientes falam. Padrões recorrentes nos comentários coletados, agrupados por tipo."
Na tela, o rótulo da genérica é "Linha geral («…»)", para não colidir com a categoria "sem assunto".

**Medido na Carbel (29/11, prévia sobre o código da branch, Shell do Render).** Tela, janela desde
02/06/2026: 31 de 82 linhas com comentário. Impresso, sem janela, todas as posições: crítica 39 de
405 (10%) na genérica; elogio 354 de 958 (37%).

**Sonda paga dos genéricos (29/11, US$ 0,0772 ≈ R$ 0,45 medidos, odômetro `sonda_genericos`).**
Reencaixe hipotético, nada gravado. Críticas na genérica (39): 13 tinham linha específica de Pa1,
17 de outra posição, 8 sem assunto, 1 não cabe — 30 de 39 descrevem caso concreto. Elogios na
genérica (354): 289 sem assunto, 59 de outra posição, 6 de Pa1. Por isso o pé descreve a
classificação ("ficaram em"), não o conteúdo ("só dizem" foi descartado).

**Custo do pedaço.** R$ 27,05 = virada (R$ 23,19) + pós-coleta seguinte à virada (US$ 0,665 ≈
R$ 3,86), pelas duas últimas linhas do log da virada. Odômetro da Carbel (`custos_execucao`, empresa
5, desde 28/11 00:00 UTC, câmbio R$ 5,80), conferido em 29/11 22:3x:
`virada_catalogo` 1× US$ 3,9982 ≈ R$ 23,19 (**bate**); `pos_coleta` 3× somando US$ 1,3925 — a de
US$ 0,665 não foi isolada linha a linha. Fora do critério dos R$ 27,05, no mesmo período:
`sonda_paga_regras_classif` R$ 13,51 + `_conferencia` R$ 1,09 (fronteiras do v3.4),
`refaz_leituras_bloqueio` R$ 0,08, `sonda_genericos` R$ 0,45, e as outras duas pós-coletas. Total do
odômetro da Carbel desde 28/11: US$ 7,9990 ≈ R$ 46,39.

**Aberto (não entra neste pedaço):**
- Reencaixe dos genéricos de crítica nas linhas específicas (a sonda mostrou que funciona). Mexe
  no dado do catálogo e no fluxo de encaixe — frente própria.
- Pa2 crítica: 19 de 23 (83%) em "não cabe", as 4 linhas zeradas. Catálogo de Pa2 não cobre o que
  os clientes falam, ou o encaixe erra — a investigar.
- Texto das linhas em avaliação pelo Alexandre (começou por Pa1-C2). Trocar texto não é troca de
  template: `Tema.nome`, `TemaCache.tema_label` e o slug das anomalias de tema (`camada2.py`) seguem
  o texto, e o texto entra no prompt do encaixe. Juntar as trocas numa frente só.
- `TemaCache.tema_label` recebe a frase da linha (`limpeza._regenerar_cache_por_vinculos`), e
  `pesquisa/contexto.render_focos` a envia ao modelo que escreve as perguntas da pesquisa. Só temas
  de crítica viram foco (`escopo._focos_tema`, `tipo == "detrator"`). Saída do modelo com a frase
  inteira ainda não conferida. A sonda (29/11) não gerou nada: 0 temas com foco no nível empresa
  (o foco de empresa lê só `agrupamento_id IS NULL`). O pipeline antigo grava com o mesmo grão
  (`pipeline.py:90`), então a lista vazia **não é efeito comprovado da virada**; se a Carbel tinha
  temas no nível empresa antes de 29/11 não foi medido.
  **Decisão do Alexandre (29/11): a tela de Pesquisa fica como está.** O foco por subpilar é o
  caminho usado; tema é opcional. **Item aberto, não defeito:** ninguém viu ainda uma pergunta gerada
  com a frase do catálogo dentro. Quando valer a pena, rodar a sonda pelo escopo de agrupamento.
- Conferir na tela: filtro de tema da aba Verbatins, lista "a voz" do Parecer, telas de Pesquisa
  (`_focos.html`, `confronto.html`). O PDF da seção 07 e o painel Top temas foram conferidos pelo
  Alexandre em 29/11.
- Sonda de jobs antes de deploy passou a olhar `empresas.pos_coleta_status = 'rodando'`, sinal
  direto de pós-coleta que a versão usada até 22:00 UTC de 29/11 não lia.

---

## 5. Os cases

**Club Med (id 16, maduro — valida o método):** ferida Pa2 Mutualidade no RA
(126/204) + ratio 0.00 + ORIGEM ruptura no Significado + confronto ponto cego Pa2
+ sonda IA ecoa. Leituras independentes, a mesma ferida. Parecer v7 aprovado.
⚠️ No DIAGNÓSTICO COMPLETO (não só RA) o gargalo é Disponibilidade (D 0.34).

**Localiza (id 17, em maturação — 1º funil comercial):** 79% RA em Pa2, ratio
0.01, nota 7,1/10. Sonda IA doura D2/Pa2. Parecer v3 aprovado como demonstração.
RA dois-modos: scorecard ON + coortes=0 (congela julho) + noturno OFF.

**Empresa 18 (laboratório):** dado de teste 16/jul — p19 "Teste Pesquisa Externa
2" (~60 respondentes seeder, 11/12 subpilares com tema); Excel de 100 linhas
importado (86, 20 pessoas ident.); **6 pessoas cruzam pesquisa+import** (CRUZA-01..
05 + TESTE-CRUZA — cross-fonte PROVADO). **p34/p36 "Teste Externa Importar
Pesquisa"** = o teste do fluxo comercial ponta a ponta: criada com perguntas
próprias (D2, A2), respondida pelo link, respostas importadas via Importar
Respostas (subpilares exatos do `subpilar_alvo`), identidade cruzou (email trouxe
o nome da pessoa existente). ⚠️ pós-coleta é assíncrono (batch Haiku): subpilar
sai NULL até drenar; temas rodam depois. Re-disparo:
`flask pipeline-pos-coleta --empresa 18 --force`.

⚠️ **CORREÇÃO 02/ago — Localiza (id 17), leitura completa:** a caracterização
"79% RA em Pa2" NÃO é artefato do RA isolado, como se supunha por analogia com o
Club Med. No **diagnóstico completo** Pa2 Mutualidade segue sendo a ferida:
**11 promotores × 879 detratores · ratio 0,01 · 902 verbatins**, de TODAS as
fontes. O RA é só 11% dos 6.123 verbatins.
Ratios por pilar (all-time): **P 1,03 · D 1,73 · Pa 1,66 · A saturado** →
**gargalo = None** (nenhum pilar <1,0). A história está no SUBPILAR: Pa2 (0,01),
P1 Calibração da Promessa (0,19), D2 Eficácia Operacional (0,27). Pa2 some no
agregado porque Pa1 tem 1.493 promotores compensando — **é a tese do PDPA
demonstrada nos dados do próprio cliente**.
Fonte RA (354): 672 verbatins, **1 promotor × 666 detratores**. Maior fonte é o
LinkedIn (356): 771 verbatins, voz de colaborador (⚠️ sensível em sala).
Janela da coleta RA: **23/06 a 09/07/2026** (17 dias, 672 casos) — ver §4.23.
Nota 7,1 do registro antigo está defasada: scorecard 31/07 = 7,75 (nosso
consumer_score); site do RA em 31/07 = nota 8, reputação 8,8, **selo RA1000**,
93,5% respondidas (418 aguardando).
Painel: Índice Geral 2.1/10, Proximity 11/100, Previsibilidade 60/100,
Engajamento 94/100, Gini 0,55. Governança: 54% dos detratores em 5 de 29 lojas
(GRU, GIG, CGH, CNF, App Google Play); cobertura 26 de 38 lojas.

## 6. Pendências (ordem de valor)

### 6.0 ✅ REFORMA DA TELA DE CRIAÇÃO/REVISÃO DE PESQUISA — CONCLUÍDA (Ondas 1+2)
Descoberto 16/jul testando o fluxo comercial. Os remendos pontuais foram
fechados (`2c5f714`, `c564e60`); Alexandre pediu a **reforma estrutural**. O
read-only amplo (17/jul) confirmou que os 4 problemas reproduziam MAS o
discriminador de fundo já existia → reforma = reorganizar + ligar cache previsto,
não reescrever. Fatiada e ENTREGUE em duas ondas (detalhe técnico §4.10 + §4.11):

**✅ ONDA 1 (`fd949fb` Live) — estabilidade + escala simétrica:**
- Separar 🔴 bloqueio de 🟡 sugestão → seções no card (`_cards.html`).
- Cachear + estabilizar o juiz LLM → `validar_pesquisa_cacheado`, cache
  `{hash, advisory}`, `temperature=0`, `try/except`; recomputa só o que muda.
- (bônus) escala simétrica no nascimento → `_com_escala_padrao` compartilhado
  matou a divergência B3.

**✅ ONDA 2 (`6c48af7` Live) — comportamento novo:**
- Subpilar AUTO-SAVE (htmx nativo, `hx-include="closest form"` preserva o
  enunciado); "Salvar" → "Salvar texto"; "✓ aplicado" efêmero via `tocada_id`.
- Porta de "pesquisa em branco": `criar_pesquisa_vazia` + `pesquisa_criar_vazia`
  + botão "Começar em branco", criação SEM LLM; estado vazio + "Adicionar
  primeira pergunta".
- `deletar_pergunta` re-sequencia 1..N (ordem fora do hash → cache preservado).
- Guard: aprovar exige ≥1 pergunta de conteúdo (âncora não conta).

Resultado: a tela deixou de mentir (veredito estável) e de perder trabalho
(auto-save), e o fluxo "espelhar cliente" (§6.1) ganhou porta própria sem LLM.
Os remendos não voltaram — a reforma substituiu a lógica de validação/edição.

### 6.1 Fluxo "espelhar pesquisa do cliente" — PROVADO ponta a ponta
Confirmado no dado real (p34/p36, empresa 18): criar pesquisa própria (perguntas
mapeadas a subpilar) → responder pelo link → importar respostas em lote
(subpilares exatos) → identidade cruza (email/id_cliente/nome). **Importar
Verbatins × Importar Respostas — NÃO são redundantes:**
- **Importar Verbatins** = âncora EMPRESA, Verbatim solto, LLM classifica. NÃO
  vira pesquisa, NÃO aparece na aba Pesquisas. Canal pra massa (CSAT/reviews).
- **Importar Respostas** = âncora PESQUISA, cria Respondente ligado, subpilar do
  `subpilar_alvo` (EXATO), formato WIDE (coluna por pergunta), aparece na aba
  Pesquisas. Modelo agora completo (email/id_cliente/nome + dropdown unidade +
  trava 1-5). É o "irmão offline do `/p/<token>`".
- **Mantém os dois.** Ideia (não decidida): reorganizar navegação num
  guarda-chuva "Pesquisas" (gerar + importar respostas); Verbatins à parte.
  Depende de fechar §6.0.

### 6.2 Testes de dono pendentes (dado real da 18)
- Confirmar a **tela de pessoa PURA vs recortada**: abrir Ana Paula (pessoa 15)
  SEM `?pesquisas=` deve mostrar as 2 fontes (pesquisa + import); COM
  `?pesquisas=19` só a pesquisa. URL pura: `/empresas/18/pessoas/15/diagnostico`.
- Teste do modelo novo do Importar Respostas: baixar o modelo da p36 (agora com
  coluna de nome), preencher linha com nome + email novo, importar, confirmar que
  a pessoa aparece COM nome (não "anônimo").
- Limpar pesquisas de teste da 18 (excluir funciona): rascunhos vazios
  (27, 29, 30, 32, 33) + prontas 0-resp (18, 22, 24). Manter p19.

### 6.3 Melhorias registradas (não urgentes)
- **Data no modelo Importar Respostas segue SEM validação** — o modelo Verbatins
  valida data (`type="date"`), o Respostas não. Ficou FORA DE ESCOPO por decisão
  do Alexandre na sessão de `5128d64` (pedido delimitado a "somente as notas").
  Fica aqui caso queira portar depois — é 1 linha, mesma família do FIX 1.
- **Filtro da aba Pesquisas**: hoje lista TODAS (inclui rascunhos vazios/0-resp)
  → polui. Considerar filtrar por `n_resp > 0` (ou não-rascunho).
- **Varredura de atributos inline**: 3 bugs da MESMA família nesta sessão
  (onchange do modelo interno, onsubmit do excluir, e antes outro onsubmit) —
  todos por interpolação/`|tojson` quebrando `on*="..."`. Vale um read-only
  varrendo os templates atrás de outros `on*=` com `|tojson` ou JS interpolado em
  atributo de aspas duplas, antes que apareçam em prod.
- Cinto UNIQUE parcial anti-corrida da trava de reenvio (2ª fatia).
- **Distribuição da pesquisa NÃO existe** — PDPA gera link mas não dispara, sem
  lista de contatos, não sabe pra quantos enviou. Vira crítico pra Office Total.
- **Pergunta-âncora de unidade** deveria puxar dos locais cadastrados (dropdown),
  não texto livre — mesma lógica do import.
- Bug menor: rotulador de temas às vezes recebe PROSA em vez de JSON (aplicar
  guard `_extrair_json_aninhado`, mesma família do fix da sonda IA).
- Paralelizar sonda IA (5-7×).
- Bug de overflow-x na tela de fontes (label de fonte mega longa).

### 6.4 ✅ Visão Financeira C-level — v1 ENTREGUE (`62ee12c`), v2 pendente
**Visão consolidada financeira pra C-level.** Equação da receita:
Receita futura = Retenção[P+D] + Expansão[Pa+A] − Custo de Conversão[4 pilares].
Valor = **antecedência** (sinal público antes da DRE). **ARMADILHA travada: NÃO
prometer número** — resolvida via cenários (a tela projeta os 3 cenários que os
NÚMEROS do cliente desenham; a régua posiciona entre eles; "deixado na mesa" =
distância entre cenários, nunca perda causal). **v1 Live** (detalhe técnico
§4.12). A pergunta "prospects adotam as pesquisas PDPA ou mantêm as deles?" ficou
mais fácil — a porta de pesquisa em branco (§6.0 Onda 2) é o caminho de "manter as
deles".
**v2 (a) ✅ ENTREGUE (`116b244`):** comparação de snapshots — foto×foto ou
foto×estado atual, delta de estado + leitura de regra, trava relação×inputs
(detalhe §4.14). A antecedência virou demonstrável.
**Ainda pendente:** (b) o R$ da Aquisição saindo da estimativa (sobrecusto
ponderado, quando houver dado pra calibrar); (c) evolução p/ cliente-vê (hoje é
interna/operador) + PDF — pede consentimento modelado com jurista (dado
financeiro do cliente).

### 6.5 ✅ MANUAIS SINCRONIZADOS (17/jul) — v2 pendente
Os DOIS manuais foram atualizados. São artefatos DIFERENTES, não cópias:
- **`PDPA_Manual_Operacao_v7`** (conceitual/método, markdown com extensão .docx —
  texto puro, edito direto, sem cirurgia XML). **v6→v7:** cap. 8 (Workflow)
  sincronizado (lista de interfaces + portas de importação + tela de Pesquisas +
  selo por fonte) e **cap. 16 NOVO = Visão Financeira** (equação virando tela,
  2 camadas, "deixado na mesa", 2 lentes, foto imutável, dado financeiro do
  cliente). Base conceitual (caps. 1-15) intocada — estava correta.
- **Manual in-app** (`docs/DESCRITIVO_EXPLORAR.md`, tela `/manual`, loyall-only) —
  **NÃO deriva do .docx** (fonte separada, e está certo assim: o .docx é método, o
  in-app é uso de tela). Era 100% abas do Explorar (21 seções). Ganhou o bloco
  **"Telas fora do Explorar"** (`68aa6d1` Live): Visão Financeira, Importar
  Verbatins, Importar Respostas, Criar e Revisar Pesquisa, Pessoa/Identidade, Selo
  de Pendência por Fonte — cada uma seção própria ancorada (`/manual#visao-financeira`),
  após a seção 20 e antes dos apêndices. Atualiza editando o `.md` (sem seed; sobe
  no deploy, cache em memória renasce no boot).

**Método que funcionou (repetir):** o assistente escreve o rascunho → o Code
VALIDA contra a tela real, corrige o que destoa, preenche as `Fonte:` com os
símbolos reais, ajusta o tom e aplica. Pegou 3 erros meus (autoria da VF,
"(sem nome)" ≠ anônimo, guard de local em empresa nova).

**Pendente (2ª passada, não urgente):** conferir contra prod as seções que PODEM
ter defasado e não foram checadas — **17 RECLAMEAQUI**, **18 REPUTAÇÃO EM IA**
(mexidas no RA dois-modos) e **19 VITRINE**. Elas ao menos EXISTEM; as 6 novas
eram ausência total.

### 6.6 🔥 CUSTO & ESCALA — varredura 18/jul (1º corte no ar)
**Gatilho:** conta Anthropic em **US$ 204/mês** (~US$ 11/dia), picos coincidindo
com coletas. Console mostra: em TOKENS o Haiku domina (150M entrada, razão 22:1);
em **CUSTO o SONNET domina** — ou seja, a cauda editorial, não a classificação.

**Retrato do banco (probe real 18/jul):** 458 MB total · `verbatim_embeddings`
**336 MB = 76% do banco** (40.808 linhas × ~8,2 KB — vetor 1536×4 bytes, bytea cru,
PK `(verbatim_id, modelo)` → trocar de modelo DOBRA em vez de substituir) ·
`verbatins` 65 MB / 54.101 linhas. Maior empresa = 15,5k verbatins (nenhuma domina).
**Hoje NÃO dói** — é preventivo. ⚠️ Empresa 16 tem verbatim desde **2016** e a poda
(`retencao-aplicar`, CLI, SEM cron) tem default 18 meses → ligar sem pensar
**apagaria 8 anos do case Club Med**.

**✅ CORTE #1 COMPLETO (`a8ff881` + `1afb286` Live):** prompt caching nas chamadas Sonnet.
Cacheados só os system ≥1024 tok: **sugestões** (~1310, maior fan-out
por-subpilar × por-loja), **anomalia** (~1280), **parecer** (~1930). Deixados de
fora SEM inflar: ações (~472), perspectiva (~551), casos (~363), seções de
relatório, e **diagnóstico (~959, fronteira)**. Trava cumprida: texto do prompt
byte-idêntico, só ganhou `cache_control`; teste `test_sonnet_prompt_caching.py`
(7 casos) mocka o client e prova a identidade por call-path. Suíte 1634 verde.
**Medir no console:** `cache_read_input_tokens` subindo + input fresco caindo.

**Follow-up do diagnóstico FEITO (`1afb286`):** `count_tokens` com key de prod deu
**1362 tok** no `leitura_diagnostico_v1.md` (a estimativa `bytes/4` subestimava
~40% — em PT o ratio é outro). ≥1024 → `cachear=True` na lambda default
(`leituras.py:284`), que serve diagnóstico de EMPRESA **e** POR-LOJA → pega os dois
com uma linha. **Os 4 prefixos ≥1024 estão cacheados** (sugestões, anomalia,
parecer, diagnóstico); os 4 pequenos ficam de fora sem inflar.
⚠️ **Lição:** não estimar token por `bytes/4` em português — medir com `count_tokens`
e key de prod.

**✅ EXPLAIN RODADO (18/jul, empresa 4 = maior, 15,5k verbatins):** as 3 queries
mais caras (vitrine, leaderboard, heatmap) rodam em **~98ms**, com **Index Scan**
(não Seq Scan) e `Buffers: shared hit` (tudo em memória, zero disco). **As queries
do Explorar NÃO doem hoje** — o 1º item do veredito E5 é PREVENTIVO, não presente.
Revisitar só acima de ~100k verbatins/empresa. Isso REORDENA a prioridade: o que
importa agora é CUSTO (dólar), não performance de leitura.

**✅ CORTE #2 FEITO (`917a96e`):** hash-skip nas Ações. Chave = sha256 canônico do
contexto que vai ao LLM + fingerprint do prompt + modelo (fecha o furo que
diagnóstico/sugestões deixam: troca de prompt não deixa ação velha viva). Coluna
nova `acoes_venda.dados_hash` (migração `a1c2e3d4f5b6`). **Pré-requisito que era
crítico:** ORDER BY determinístico nos exemplos — sem ele os 3 reps variavam sem
dado novo → hash instável → skip inútil. Fim do delete-all: reconcílio (hash bate =
mantém 0 LLM · difere/novo = regera · alvo sumiu = poda · falha de LLM = apaga, não
deixa velha). Prova: coleta sem mudança = **0 chamadas LLM**; com 1 alvo alterado =
**1 chamada**. Era ~23 Sonnet toda coleta.
**#5 (janela 6 meses nas ações) — JÁ ESTAVA APLICADA:** a geração usa
`filtro_janela(data_corte)` com 180d (`get_janela_dias`), tanto na seleção de temas
quanto no contexto; cruzamentos nascem windowed. Tema de 14 meses sem voz recente já
não vira ação. Nada a fazer.

**✅ CORTE #4 FEITO (`3b1ea23`):** split cabeça-barata × cauda-cara no pós-coleta.
⚠️ **A premissa inicial estava ERRADA** — a noturna NÃO forçava (`run_noturna.sh:60`
chama sem `--force`; o `force=True` só está nos caminhos manuais/on-demand, onde deve
estar). O probe de prod também **derrubou a hipótese do RA**: só 16/17 têm fonte RA e
ambas com 0 casos sem desfecho; as de maior volume (6 Hermes Pardini 1959 coletas ·
4 BH Airport 1040 · 5 Grupo Carbel 720) **não têm RA**. O culpado real era um **CICLO
VICIOSO**: o gate barrava ANTES da classificação → `subpilar_null` acumulava → passava
de 5 → `deve_reprocessar` disparava a cauda inteira. Com média de 0,26 novos/coleta,
~20 coletas para detonar tudo. **O próprio gate criava a condição que o anulava.**
- **CABEÇA (sempre):** classificar verbatins novos (Haiku, incremental) + classificar
  desfecho RA. Rodando sempre, `subpilar_null`/`desfecho_null` ficam em 0 → ciclo
  desarmado na raiz.
- **CAUDA (gateada):** embeddings → temas/clustering → cruzamentos → ações → ratios →
  anomalias → governança → diagnóstico → perspectivas → sugestões → por-loja →
  relatórios → leituras. **Embeddings ficam na CAUDA** (API por-verbatim e só servem à
  clusterização, que é cauda — deferir é de graça).
- **Novo sinal do gate:** verbatins com texto SEM embedding (não olha mais
  subpilar/desfecho, que viraram cabeça). **Self-regulating:** empresa de baixo volume
  acumula e roda a cauda UMA vez para tudo, em vez de detonar pela metade.
- **Limiar por empresa:** `empresas.pos_coleta_limiar` (migração `b2d3f4a5c6e7`),
  default **10** (era 50), NULL herda o default.
- ⚠️ **Colisão resolvida:** o novo sinal é o MESMO critério do selo de pendência
  (`5128d64`/`f3c7517`). Sem ajuste, o selo ficaria aceso por semanas em empresa de
  baixo volume (material esperando de propósito). Fix: os dois selos só acendem quando
  `n_pendente ≥ limiar` — quando a cauda VAI rodar.
- **Crash-recovery mid-cauda:** o sinal residual já existia — `pos_coleta_status`
  ='rodando' stale = cauda morta no meio mesmo após embedar. Watchdog re-roda
  interrompida com force, antes do guard de pendência.

**📊 MEDIÇÃO (19/jul, console Anthropic — a validação da frente):**
- **Corte #1 PROVADO diretamente** (aba Cache): **Claude Sonnet 4.6 com amortização
  14,6×** — cada bloco gravado em cache foi lido ~14,6 vezes, ou seja, o prefixo que
  era pago inteiro em toda chamada agora é pago 1× e reusado a 0,1×. Leitura de cache
  **+85,1%** vs. 7 dias anteriores; input NÃO-cacheado **−39,9%**. (A taxa de 1,9% em
  Sonnet parecer baixa é normal: só o prefixo é cacheável, o payload variável não —
  o que importa é a amortização, não a proporção.) Haiku (1,57×) já tinha cache antes.
- **Corte #2 instalado e gravando:** `dados_hash` populado nas ações regeneradas
  pós-deploy (29 de 337 — as demais são antigas, não tocadas).
- **Corte #4 instalado, AINDA NÃO EXERCITADO:** migração aplicada
  (`pos_coleta_limiar` existe; NULL = herda default 10, por desenho, não é bug).
  Como quase nada coletou (só Club Med ligado), o gate ainda não teve volume pra
  barrar/deixar passar. **Será testado de verdade ao ligar a 2ª empresa.**
- ⚠️ **CONFOUNDER honesto:** a queda de custo do mês começou em **11-12/jul**
  (US$ 12→3,5), ANTES dos cortes (18/jul) — é efeito de ter desligado a noturna de
  várias empresas, não do código. O único dia que reflete os 4 cortes é 19/jul
  (US$ 2,48 cobrindo a noite + a noturna). Encorajador, mas com 1 dia e menos
  empresas que o baseline. **Baseline pra comparar depois:** US$ 204/mês,
  ~US$ 11/dia com 8 empresas, picos de US$ 25-27.
- **Próxima medição (a que importa):** ligar a 2ª empresa e medir o **custo marginal
  por cliente** — é o número da margem do PDPA.

**Fila de corte (ordem):**
1. ✅ Prompt caching (`a8ff881`).
2. ✅ **Hash-skip nas Ações** (`917a96e`) — `acao.py:242` apaga TUDO e regenera ~23 Sonnet a cada
   coleta, sem o hash-gate que diagnóstico/sugestões já têm. Desperdício limpo.
   ⚠️ definir a chave de hash certa (temas + cruzamentos) — chave errada deixa ação
   velha sobreviver.
3. **Warm dos 5 relatórios** — roda incondicional (`pos_coleta.py:990`), regenera
   seções que ninguém vê entre coletas. Gate ou lazy.
4. ✅ **Gate cabeça×cauda** (`3b1ea23`) — era "force=True", virou split (`orquestrador.py:250`) — bypassa o gate que JÁ EXISTE
   (`pos_coleta.py:864`, limiar 50): a cauda inteira roda mesmo com 3 verbatins novos.
5. ✅ **Janela 6 meses nas ações** — já estava aplicada (180d) (decisão de método do Alexandre) — melhora
   qualidade e faz o hash bater mais.
6. ✅ **Follow-up do diagnóstico** (`1afb286`): rodar `count_tokens` no `leitura_diagnostico_v1.md`
   com key de prod; se ≥1024, é `cachear=True` de UMA linha (alto fan-out).

**Escala (não custa dólar, mas derruba com cliente grande) — veredito E5:**
1º **Queries do Explorar** (MODELAGEM) — `verbatins` só tem índice de coluna única;
   não há composto `(empresa_id, subpilar, tipo)`. Toda aba re-agrega a empresa
   INTEIRA, all-time; leaderboard dispara 5 passadas full-empresa; **Vitrine
   materializa todo rating em Python** (`ui/__init__.py:4219-4229`). Pode bater o
   timeout de 120s do gunicorn.
2º **Pós-coleta em daemon-thread do worker WEB** (MODELAGEM) — sem timeout, dyno
   2GB; clustering superlinear (OOM a 5k×6KB); ratios/anomalias delete-all +
   reinsert **linha-a-linha** all-time. Cliente grande na coleta derruba o SITE.
3º **Pool** — 15 conexões/worker, daemon-threads sem cap competindo com as 4 HTTP.
4º **Retenção ausente** em séries/caches (`temas_snapshot`, `sonda_ia_*`,
   `relatorio_cache`) — crescem pra sempre; a poda só cobre `verbatins` e não roda.

**Plano (a) resolve:** disco, RAM, workers. **Modelagem (b) NÃO:** índices,
varredura all-time, full-recompute, agg-em-Python, retenção.

**Ideia registrada:** ratios incremental — recalcular só os **meses tocados** pelos
verbatins novos (não "últimos 30 dias" fixos: coleta de RA traz thread velha).
Ganho de tempo/RAM, não de dólar.

**Probes prontos** (rodam no Shell do Render, já usados): tamanho por tabela,
contagem, por-empresa. Os 3 EXPLAIN ANALYZE do Code **ainda não foram rodados** —
confirmariam se as queries já doem ou é preventivo.

### 6.7 ✅ TEMA DECLARADO NA PERGUNTA — ENTREGUE (`9894055`, ver §4.19)
**O problema (achado no teste de dono da Onda 1):** resposta de pesquisa costuma ser
curta ("Bom", "Ruim") e **não clusteriza** — a p41 deu **0 temas**; a p19 (comentários
em frase) deu 370. Sem tema, ficam vazios **Plano de Ação, Cruzamentos e Propagação**,
porque todos leem `verbatim_temas`.
**Por que é grave:** para cliente SEM voz pública (Office Total: zero review, zero RA,
única fonte = pesquisa), isso zera metade do produto. Para Club Med (milhares de
reviews) a perda parece pequena — foi o que mascarou o problema.

**A solução desenhada (Alexandre):** o operador **DECLARA** um tema ao montar cada
pergunta ("atendimento telefônico"); toda resposta àquela pergunta recebe esse tema
**direto** — sem embedding, sem clustering, sem LLM. Ele sabe o que está investigando;
fazer o sistema adivinhar seria pior.

**⚠️ REJEITADO — concatenar tema+texto** (`"atendimento telefonico - Ruim"`): parece
"não precisa fazer nada", mas (1) o clustering passaria a agrupar pelo PREFIXO, então
resposta rica perderia o achado do próprio texto; (2) contamina a citação do Parecer
(deixa de ser a voz do cliente); (3) paga embedding à toa; (4) é irreversível.

**Viabilidade CONFIRMADA por read-only (T1-T8) — tudo gira em UM campo:**
- Leitores de `verbatim_temas` se dividem: a **Família A** (catálogo, Mapa, cobertura,
  propagação, Painel, retorno) NÃO filtra e enxergaria o tema declarado; a **Família B**
  (**Plano de Ação** `acao.py:116/152`, **Cruzamentos** `cruzamento.py:99/237`,
  **Anomalias** `camada2.py:262`, `combinador.py:69`) filtra
  **`bucket_chave IS NOT NULL`** e ficaria CEGA.
- **A chave da viabilidade:** `bucket_chave` (= `agrupamento:subpilar:tipo`) é
  **derivável na hora** — a pergunta dá o subpilar, o local dá o agrupamento, a nota dá
  o tipo. **Se o vínculo nascer com bucket preenchido, flui para TUDO sem tocar em
  nenhum consumidor.** Não é reformar quem lê; é o escritor nascer certo.
- **`origem='manual'` é obrigatório** — senão `_zerar_vinculos_llm` apaga o vínculo no
  próximo pipeline. (Hoje NENHUM caminho grava origem='manual'; seria inédito.)
- **Nada quebra:** o modelo `Tema` não tem metadado de clustering (centroide é derivado
  na leitura); `criar_tema_manual` (api/temas.py:97) já cria tema válido. O modo de
  falha seria **omissão silenciosa**, não erro.
- **Cruzamento SEMÂNTICO fica de fora** (exige centroide → exige embedding).
  **Decisão travada: NÃO embedar resposta curta** — "Ruim" não tem o que cruzar por
  significado, e se todos os temas forem declarados pelo operador o cruzamento entre
  eles é redundante (ele escreveu os dois). Resposta rica clusteriza sozinha e ganha
  embedding de qualquer jeito.
- **Alarme falso registrado (não corrigir agora):** se um verbatim tiver tema declarado
  + tema descoberto, o cache conta 2× e o live 1× → sinal falso de "cache defasado"
  (`cobertura.py:90`, `watchdog.py:93`). Raro (exige resposta longa que clusterize).

**Decisão em ABERTO antes de implementar:** como o operador declara o tema na tela de
criação da pesquisa — campo livre? escolhe entre temas existentes da empresa? cria novo?

**Alternativa que JÁ FUNCIONA para pesquisa aberta:** se o cliente quer resposta aberta
sem direcionar tema, importar como **Verbatins solto** (LLM classifica, temas por
clustering). A regra prática: **resposta longa/aberta → Importar Verbatins** (deixa o
sistema descobrir) · **resposta curta/pergunta fechada → Importar Respostas com tema
declarado** (você diz o tema, porque a resposta não diz).

### 6.8 Manchete da capa (Resumo Executivo / Diagnóstico Pontual) — BUG, adiado
Diagnosticado 02/ago, **não corrigido** (adiado por não aparecer no Parecer
doc-ouro, que é o que vai impresso). Dois defeitos no mesmo lugar:

- **BUG 1 — afirmação falsa fossilizada.** A capa da 17 diz "Precisão… ratio
  1,03, o pior pilar da operação", texto gerado sob a regra ANTIGA (min-ratio) e
  preservado em cache por skip-de-hash. Com a regra canônica o gargalo é None.
  É a MESMA frase fóssil que a leitura diagnóstica de P1 tinha — aquela foi
  corrigida por regeneração (botão existe); a capa **não tem esse caminho**
  (GAP de UI registrado).
- **BUG 2 — a capa não enxerga subpilar (estrutural).** `payload_capa`
  (`resumo_executivo.py:311-327`) carrega SÓ ratio agregado de PILAR. Pa2 da 17
  (ratio 0,01 · 879 detratores · 902 verbatins) é invisível por construção.
  **Num método cuja tese é "o agregado esconde onde dói", a capa do entregável
  lê o agregado.** Pior: o prompt (`llm_secoes.py:117-133`) PEDE subpilar
  nomeado com ratio, mas o payload só entrega código sem nome e sem ratio. E
  `verbatins_choque` só coleta detratores do pilar-gargalo, então subpilar podre
  fora dele nem entra no soco.
- **Alcance:** só Resumo Executivo e Diagnóstico Pontual (4 superfícies — 2
  telas + 2 PDFs, via `gerar_capa_choque`, mesmo `escopo_hash`).
  **O Parecer Loyall doc-ouro NÃO lê `secao='capa'`** — capa estática e tese
  própria (`parecer_sintese`), que já fala em subpilar.
- **Decisão de método travada:** quando implementar, a manchete sai SEMPRE do
  **subpilar de pior ratio com massa relevante**, mesmo havendo gargalo de
  pilar. Piso: `prom+det ≥ 30` (precedente `VOLUME_CONFIANCA_ALTA`), medido
  sobre massa valenciada (o cap inferior 0.0 faz subpilar com prom=0 e poucos
  detratores "ganhar" por ruído). Empate → maior massa. Fallback 30→10→neutro,
  nunca afirmação falsa. `sem_lastro` sai sozinho (total 0).
  ⚠️ Muda a capa de TODOS os clientes, inclusive os com gargalo real (Club Med,
  Parecer v7 aprovado) → **exige gate antes/depois como o da §4.21**.
- **Regenerar só a capa:** apagar a linha `(empresa_id, escopo_hash,
  secao='capa')` + re-render. Não há botão de UI (ao contrário das leituras
  diagnósticas, que têm). Registrado como GAP.

### 6.9 Citação × tema desalinhada no Parecer — adiado
Na página "A voz, em detalhe" da 17, o tema "demora atendimento · 105" traz
citação sobre erro de cadastro no app, em espanhol. Causa: `_citacao`
(`parecer.py:274-293`) exige match literal de prefixo-5 contra um label que é
paráfrase → quase sempre falha → cai em `cands[0]`, que na rota de relink
(`limpeza.py:_regenerar_cache_por_vinculos`) é **ordem arbitrária** (grava sem
ORDER BY). **Não é problema de idioma** — voz em espanhol é legítima; o
problema é o casamento com o tema.
Proposta robusta registrada: gravar `citacao_verbatim_id` no build do
`TemaCache` = membro de maior cosseno com o centróide (embeddings já existem);
render O(1). Requer migração.

### 6.10 Observabilidade de coleta RA — frente própria
Ver §4.23. Runs de thread não deixam registro em `coletas_execucoes`;
`fonte_coorte_coleta` nunca foi escrita; `ra_janela_meses`/`ra_max_casos`
saíram da UI sem registro. Coletas pagas falhando em série, invisíveis ao
sistema.

### 6.11 Corte da Vitrine POR FONTE — estrutura aprovada, valor pendente
Ver §4.24. Estrutura desenhada e aprovada:
`"nota_corte": {"estrela": 4.5, "reclame_aqui": <calibrado>}` — raio de 2
call-sites. **§7-compatível:** o eixo FONTE escolhe a escala, o eixo SETOR
escolhe o mercado, empresa NUNCA é chave.
**O valor não pode ser chutado** — o Manual cap. 15 e o §7 exigem corte de
mercado medido contra concorrentes reais. Precisa de calibração com dados de
RA de vários players do setor (Movida, Unidas, Hertz). É trabalho de método,
não de código.
Gate quando for implementar: rodar a comparação em todas as empresas e
dimensionar o falso-negativo (quantas saem de vermelho para neutro/verde).
**Sub-decisão em aberto:** usar `finalScore` (composto, 8,8 / RA1000) em vez de
`consumerScore` (7,75)? O composto é o que o consumidor vê primeiro no perfil
e o que decide entrada no shortlist — mas embute resposta e resolução, que são
conduta, não vitrine. Decidir junto com a calibração.

### 6.12 ✅ Copy dos cards do Painel — RESOLVIDA (`9e0b51e`, §4.25) · faixa × régua PENDENTE
**Não é bug de cálculo.** `calcular_indice_geral` está CORRETO:
`min(pior_pilar, média_ponderada) × 2`, cap 10. Empresa 17: pior pilar 1,03 →
índice 2.1. A justificativa é boa (impedir que Pa1 em 9,99 mascare Precisão em
1,03).
**O problema é a EXPLICAÇÃO do card:** diz *"Pilar travado puxa o índice para
baixo"*. "Travado" é vocabulário de GARGALO — e a 17 não tem gargalo. O texto
sugere penalidade condicional que não existe: o que acontece é que o pior pilar
define o teto, havendo gargalo ou não. Mesmo problema no card Proximity
(*"O pilar gargalo puxa para baixo"*).
**Efeito real:** o dono do método leu a tela e concluiu que havia bug. Se
confundiu ele, confunde o cliente.
Copy proposta (a última frase DERIVADA do dado, nunca hardcoded):
> "Não é média — é o pior pilar que define o teto. O Lastro é sequência: um elo
> fraco limita o conjunto, mesmo com os outros fortes. Aqui, {pilar} em {ratio}
> é o teto."
⚠️ **Achado de método maior, separado:** a FAIXA do Índice (≥7 saudável, 5-7
atenção, <5 crítico) está desalinhada da RÉGUA DE RATIO do método (2,0-5,0 =
"boa a excelente"). Pela fórmula, o pior pilar precisa de ratio 3,5 para o
índice chegar a 7. Uma empresa com todos os pilares em 2,0 — "boa" pela régua de
ratio — recebe índice 4,0, rotulado "crítico". As duas escalas foram calibradas
separadamente e não conversam. Recalibrar é frente futura com gate comparativo.
⚠️ Menor: **Concentração 7% "Sistêmico"** (top-5) no Painel convive com **Gini
0,55 "Média"** e "54% em 5 lojas" na Governança — métricas diferentes, palavras
que se contradizem na frente do cliente.

### 6.13 Dívidas de escala dos indicadores do Painel — reveladas pelo probe (03/ago)
Dois achados do probe da distribuição (todas as empresas, 6 indicadores lado a
lado). **Não são copy** — a §4.26 resolveu a EXIBIÇÃO; o número em si continua
devendo. Ambos exigem gate comparativo.

- **(i) Previsibilidade: o default 70,0.** Empresa sem dispersão medível recebe
  70,0 e o exibia como medição. O guard T1 (§4.26) resolve a tela, mas o valor
  continua nascendo 70,0 no motor — qualquer consumidor que leia
  `previsibilidade` sem passar pelo guard vê uma empresa vazia como "quase
  estável". Varrer consumidores e decidir se o motor deve devolver None.
- **(ii) O Índice Geral nunca sai de "crítico".** Probe em prod: o teto de TODA
  a base é **3,1** (BH Airport); depois 2,1 (Localiza), 1,5, 0,9, 0,8, 0,5.
  A faixa exige **≥7 para "saudável"**, o que pede o pior pilar em ratio 3,5.
  **100% das empresas reais estão em "crítico".** Um rótulo que nunca varia não
  informa — e ainda desalinha da régua de ratio do método (2,0-5,0 = "boa a
  excelente"), conforme já registrado em §6.12.
  Recalibrar a faixa é frente futura: exige gate comparativo entre todas as
  empresas (quantas mudam de rótulo) e decisão de método sobre o que "saudável"
  deve significar na escala do Índice.

### 6.14 Colapsar os dois desligadores do modo padrão do RA — com gate (03/set)
Opção **B** da frente do checkbox (§4.60.2), **adiada com motivo**. Hoje o modo
padrão tem **dois** desligadores para um conceito só ("está ligado?"):
`ra_padrao_off = coortes <= 0 OR cap <= 0` (`ui/__init__.py:165`). É o §7 — uma
fonte de verdade por conceito — violado na superfície de entrada.

**A proposta:** em `padrao`, a única verdade passa a ser o **cap** (0 = não
coletar, ≥30 = coletar); `ra_coortes_ativas` volta a significar só "número de
coortes" no modo completo, e o checkbox desaparece.

⚠️ **Por que NÃO foi feito junto com a Fatia A:** `planejar_coortes` corta em
`n <= 0` **antes** do ramo do padrão (`reclame_aqui.py:759-760`). Hoje, fonte com
`coortes=0` e `cap>0` está desligada; sob B ela **passaria a coletar aberturas
pelo cron**. Isso é aumento de gasto que ninguém pediu — a §13 do `CLAUDE.md`.

**GATE, antes de qualquer linha de código** (read-only, custo US$ 0):

```sql
SELECT id, empresa_id, ra_modo, ra_coortes_ativas, ra_max_casos
  FROM fontes
 WHERE conector_tipo = 'reclame_aqui' AND ativo = true
   AND COALESCE(ra_coortes_ativas, 1) <= 0
   AND COALESCE(ra_max_casos, 250) > 0;
```

**Se voltar zero linhas, B é barata** (nenhuma fonte muda de comportamento) e a
frente se reavalia. **Se voltar alguma**, cada uma exige decisão: era desligada de
propósito, ou é vítima do mesmo checkbox? Contar não basta — **listar**, porque a
resposta é por fonte.

### 6.15 O no-op silencioso do `coletar_local` + o `tem_fontes` que conta fonte inativa
Frente própria, **deliberadamente fora** da fatia de tela do §4.60 (decisão de
03/set: *meia correção que parece inteira é pior que nenhuma*). São dois defeitos
que se sustentam mutuamente, e corrigir só o de cima esconde o de baixo:

- **`tem_fontes = bool(fontes_w)`** (`ui/__init__.py:265`) conta fontes, **não
  fontes ativas**. É o guard do botão "🔄 coletar" (`local_card.html:25`), então o
  botão aparece em local com zero fontes ativas. Trocar por `fontes_ativas > 0` é
  uma linha — e muda a tela de **toda** empresa, inclusive as maduras.
- **O no-op silencioso** (`orquestrador.py:448`): sem fonte que passe no filtro,
  `coletar_local` devolve `{"erro": "local não tem fontes ativas"}` **dentro da
  daemon-thread**, e `_rodar_async` descarta o retorno. **Sem log, sem linha em
  `coletas_execucoes`** — e a tela já respondeu 202 "🔄 Coletando…". Mesmo padrão
  em `orq:342` (conector não suportado, antes de criar a execução).

⚠️ **Por que juntos:** consertar só o `tem_fontes` faz o botão sumir no caso
conhecido e **deixa o no-op de pé** em todos os outros caminhos que chamam
`coletar_local` (cron, agrupamento, API). O sintoma sai da tela; a mudez fica.
É a §9 do `CLAUDE.md` — o lugar de corrigir é onde a ausência de execução deixa
de ser exibida como execução, não onde ela some da vista.

### 6.16 Consumir o gerador do Apify em vez de materializar em lista (degrau 2)
Frente própria, **registrada e não aberta** (03/set). Citada por comentário em
`reclame_aqui.py` (o aviso do `RA_CAP_THREAD_SEGURO`) — esta seção existe para que
aquela referência aponte para algo.

`iter_dataset` (`apify.py:144-166`) **já é gerador**, paginado de 1.000. Mas
`run_and_collect` (`:227-228`) faz `list(iter_dataset(ds))` e **materializa o
dataset inteiro**; `coletar_threads` depois só faz `for item in items:` — nunca
precisou da lista.

⚠️ **É aqui que o OOM de julho realmente morava.** O §4.27.1 concluiu *"o OOM era o
PAYLOAD, não o volume"* e a conclusão está certa, mas incompleta: o payload só
derruba o worker porque é **multiplicado pelo dataset inteiro em memória**. Com
consumo lazy, o pico cai para ~1 página, e o tamanho do item deixa de governar.

**O que isso destrava:** foi o medo do OOM que fez o modo padrão nascer sem a
thread (§4.27.2) e que hoje sustenta o aviso acima de cap 250. Resolvido, o teto
sai do caminho e backfill grande volta a ser possível pelo worker.
**Gate quando for implementar:** medir o pico de memória de um run com thread em
dataset grande, antes e depois — a afirmação "cai para 1 página" é raciocínio, não
medição.

### 6.17 "Padrão" × "completo" mandam o MESMO input — os dois modos ainda existem?
Achado de 03/set, **não é problema**: registrado e parado por decisão.

Depois de `9a3d298` (§4.60.6), `includeInteractions` é `True` incondicional. Logo
os dois modos produzem **input idêntico ao actor** — mesmo payload, mesmo custo,
mesmo texto. A diferença sobrevivente é só de **cadência e arquitetura**:

| | padrão | completo |
|---|---|---|
| input do actor | idêntico | idêntico |
| `planejar_coortes` | `{"acao":"amostra"}`, LATEST+cap | coorte mensal / mega |
| cron | `pdpa-ra-aberturas` (semanal) | `pdpa-ra-coortes` (mensal) |
| ledger de coorte | não | sim |

**A pergunta que fica:** se o que separa os modos é a cadência, o nome deveria ser
da cadência — não de "quanto se traz", que virou igual. Era o **degrau 3** da
proposta de 03/set, e continua fechado.

⚠️ **Não abrir junto com outra coisa.** Renomear/fundir modo mexe em
`ra_modo`, nos dois crons, no card da fonte e no `planejar_coortes` — e o §7 já
cobrou caro por conceito que vive em três lugares. Quando abrir, é frente inteira,
com inventário por grão (§7).

### 6.18 🔥🔥 AUSÊNCIA EXIBIDA COMO VEREDITO — 13 de 24 empresas em "crítico" sem medição
**PRIMEIRA da fila.** Medido em prod (03/set, `scripts/probe_piso_do_teto.py`):
**13 das 24 empresas não têm nenhum pilar mensurável** e, mesmo assim, exibem
**Teto do Lastro = 0,0 · faixa "crítico"**. Entre elas **Azul, Nestlé, Nespresso,
Iguatemi e TechMahindra** — cadastradas, ainda sem coleta.

**A primeira coisa que o painel diz sobre um cliente novo é o pior veredito
possível.** É a §9 do `CLAUDE.md` no exemplo que ela própria cita, em escala.

#### 6.18.1 A cadeia, medida
`_base_indice` (`api/painel.py:599`) com `total_volume == 0` devolve
`(0.0, None, 0.0)` → `_normalizar_indice(0.0)` = **0,0** →
`faixa_indice_geral(0.0)` = **"critico"**. Ausência entra como número e sai como
veredito, indistinguível de uma empresa medida e ruim.

#### 6.18.2 ⚠️ O zero é RE-FABRICADO pelos callers — devolver `None` não basta
Inventário dos consumidores (§5: *quem consome, e em que momento?*). O `0.0`
não mora só no `_base_indice`:

| Onde | Código | Efeito |
|---|---|---|
| `ia/contexto.py:42` | `calcular_indice_geral(matriz) if matriz else 0.0` | ⚠️ **o contexto do LLM recebe 0,0** — §12: o consumidor que ESCREVE carrega o fóssil para dentro de texto novo |
| `relatorios/resumo_executivo.py:287` | `n1.get("indice_geral") or (… if matriz else 0.0)` | impresso que vai ao cliente |
| `relatorios/diagnostico_pontual.py:454` | idem | impresso que vai ao cliente |
| `ui/__init__.py:5950` | `score=calcular_indice_geral(matriz)` | score do ranking |
| `governanca/metricas.py:229-230` | `indice0` / `indice1` | delta da Trajetória |

⚠️ **E o `or` é um segundo defeito da mesma família:** `n1.get("indice_geral") or …`
descarta um Teto **legitimamente 0,0** (falsy) e recomputa. Falsy tratado como
ausente — o espelho exato do bug principal.

**Consequência de escopo:** a frente é `None` no motor **+ varredura dos 5
callers**, não uma linha. §11: a varredura cobre **tela E impresso** no mesmo
passo, e os dois impressos estão na lista.

#### 6.18.3 Por que esta vem primeiro
- **Não exige decisão de método.** *Ausência não é zero* — não há régua a calibrar,
  faixa a recortar nem gate comparativo a rodar.
- **O que declarar é óbvio:** *"sem base para medir"* no lugar de 0,0/crítico.
- **Gate trivial:** por definição só muda empresa com volume mensurável **zero** —
  não há leitura a perder, porque não havia leitura.
- **Alcance:** 13 de 24 hoje, e **toda empresa nova** amanhã, por construção.

#### 6.18.4 Em aberto (execução, não método)
1. O que o card, a manchete e o Leaderboard mostram no lugar do número. O Índice
   PDPA já é a manchete desde `4744c9f`, o que reduz o dano.
2. Se `None` sai do ranking ou entra como "não medido" no fim — **não** como 0.
3. O `or` falsy: trocar por checagem explícita de `None` nos dois impressos.

---

### 6.19 O piso de volume do Teto do Lastro — frente PONTUAL (só a BEXP)
**SEGUNDA da fila.** Registrada em 03/set; o probe reduziu o escopo do que
parecia. Veredito medido: **4 empresas com o Teto governado por pilar abaixo do
piso 30 — mas 2 são bases de teste (18, 20) e 1 tem Teto 3,0 (25)**. **Só a BEXP
(27) é caso real:** Teto **0,0** definido por **15 verbatins** de Precisão numa base
de **1.006**, com **Índice PDPA 85,8** no mesmo painel.
✅ O probe é fiel: a linha da 27 saiu `Teto 0,0 · PDPA 85,8`, igual à tela.

#### 6.19.1 Existe piso hoje? NÃO
`_base_indice` (`api/painel.py:599-628`) só exige `total > 0` para um pilar entrar
na eleição do pior — **um pilar com 1 verbatim é "mensurável"**.

#### 6.19.2 São a mesma agregação? NÃO — e é por isso que divergem
Não é bug: são **duas operações diferentes sobre os mesmos 4 pilares**.

| | Índice PDPA (`painel.py:679`) | Teto do Lastro (`painel.py:631`) |
|---|---|---|
| Fórmula | `(prom + conv·0,5) / (prom+conv+det) × 100` | `_normalizar_indice(min(pior_pilar, média))` |
| Operação | **proporção ponderada por volume** | **mínimo** |
| 15 em 1.006 | dilui (é 1,5% do denominador) | **decide sozinho** |

⚠️ **O `min` é cego a volume POR CONSTRUÇÃO**, e isso é deliberado: o docstring diz
que ele "impede que um pilar saturado (Pa1 9.99, alto volume) mascare um pilar
crítico via média". O argumento anti-masking é bom — **mas pressupõe que os dois
pilares têm peso probatório comparável.** Com 15 contra ~900 a premissa não vale, e
o remédio vira a doença: em vez de o volume mascarar o crítico, o ruído mascara a
operação.

#### 6.19.3 ⚠️ A FRASE DA FRENTE
> **A afirmação mais forte tem o requisito probatório mais fraco.**

| Afirmação | Governa o quê | Piso de volume |
|---|---|---|
| "este pilar tem FERIDA INTERNA" (Fatia 7) | nada — é declaração secundária | **≥ 30** |
| "o TETO da operação é 0,0" | a manchete, a faixa, o Leaderboard | **nenhum** |

O docstring de `pilares_com_ferida_interna` (`painel.py:538-554`) já escreveu a
regra que falta aqui: *"Subpilar ABAIXO do piso NÃO gera declaração e NÃO vira
'saudável': apenas **não sustenta veredito**"* — com o piso sendo
`VOLUME_CONFIANCA_ALTA` (30), *"o MESMO piso que o sistema já usa no grão subpilar,
não número novo"*.

**Quinze manifestações sustentam SINAL, não VEREDITO que governa o indicador
principal.**

⚠️ **É a §7 (*a régua tem grãos*) na DIREÇÃO INVERSA.** Nos casos anteriores o grão
de CIMA estava tratado e o de baixo ficava (§4.56). Aqui é o contrário: a Fatia 7
acertou o raciocínio e o aplicou ao grão de BAIXO, e o de cima ficou de fora.
**O inventário por grão não tem direção preferencial** — quem varreu num sentido
ainda não varreu no outro.

#### 6.19.4 O que declarar no lugar (proposta, não decidida)
> **Teto do Lastro — não determinado.** Precisão tem 15 manifestações (piso: 30).
> Abaixo do piso o pilar não sustenta veredito; acima dele, o Teto volta a ser
> calculado.

#### 6.19.5 Em aberto — decidir ANTES de codar
1. **Piso 30 reusado ou piso próprio?** Reusar `VOLUME_CONFIANCA_ALTA` é
   §7-compatível (não inventa número) e cita precedente da Fatia 7.
2. **Se o pior pilar não passa no piso, o Teto usa o pior ENTRE OS QUE PASSAM, ou
   não determina?** ⚠️ Escolher a primeira sem declarar o pilar excluído recria o
   masking que o `min` existe para evitar.
3. ⚠️ **Muda o Teto de empresas com leitura real** → exige gate antes/depois nos
   moldes da §4.21. É o que a §6.18 **não** exige, e é por isso que vem depois.

#### 6.19.6 A medição que fechou o escopo
**`scripts/probe_piso_do_teto.py`** — read-only, US$ 0. Por empresa: quem governa o
Teto, com quanto volume, Teto e PDPA lado a lado, marca `⚠️ ABAIXO DE 30`, e separa
as empresas sem pilar mensurável (§6.18).
⚠️ Calcula sem os filtros do painel (período/fonte/escopo) — serve para **ordenar o
parque**. A fidelidade foi conferida contra a tela na empresa 27 e bateu.

### 6.20 🔥 A sonda de IA não tem botão — e a empresa nova fica um mês afirmando sobre ela
Frente registrada em 03/set. **O caso de hoje é o argumento:** a sonda foi
necessária para a BEXP, **não havia onde rodá-la**, e a saída foi shell de
produção — exatamente o que a §16 diz que deveria ser exceção, não caminho.

#### 6.20.1 O estado, medido
Varredura das quatro superfícies possíveis:

| Superfície | Resultado |
|---|---|
| UI (`src/ui/__init__.py`) | só **leitura** (aba, série por competência) |
| API (`src/api/`) | **zero** ocorrências de "sonda" |
| Flask CLI | **25 comandos** registrados, **nenhum** de sonda |
| Chamadores de `rodar_sonda_mensal` | **um**: `scripts/sonda_ia_mensal.py` |

Único gatilho: cron `pdpa-sonda-ia`, `"0 5 1 * *"` — **dia 1, mensal**
(`render.yaml:108`). Alvo = `_empresas_alvo()`, toda empresa com ≥1 verbatim, sem
flag e sem opt-in.

#### 6.20.2 ⚠️ Não é conveniência — é uma janela de um mês afirmando sobre o vazio
**Empresa cadastrada no dia 2 fica até o dia 1 seguinte sem sonda.** E nessa
janela o Parecer dela sai afirmando sobre sondagem inexistente — os quatro blocos
da §6.21. **A BEXP é exatamente esse caso, e é a empresa nova onde a conversa
comercial está.** Os dois defeitos se multiplicam: um cria a ausência, o outro a
preenche com conclusão.

#### 6.20.3 Os três requisitos do botão (travados)
1. 🔒 **Custo declarado ANTES do clique** (§13). Mesmo padrão do card de RA, que já
   põe o valor no `hx-confirm`. **~US$ 0,12/empresa** — medido em 03/set na BEXP
   (US$ 0,118, 27 respostas = 3 modelos × 3 perguntas × 3 reps).
   ⚠️ O docstring dizia **US$ 0,55**, ~4,7× o medido, e nunca havia sido conferido.
   Corrigido no mesmo commit desta seção, nas **duas** cópias (`sonda_ia_mensal.py`
   e `DESCRITIVO_EXPLORAR.md`) — §7, e a regra dos dois manuais.
2. 🔒 **Idempotência VISÍVEL.** `sondar_empresa` já pula competência concluída e não
   re-cobra (`sonda.py:60-61`) — mas **isso não aparece na tela**, e o operador
   clica duas vezes achando que gastou de novo. O botão declara o estado da
   competência corrente ANTES do clique: *"já sondada neste mês — rodar não
   re-cobra"* × *"não sondada — vai cobrar ~US$ 0,12"*.
3. 🔒 **Escopo travado por CONSTRUÇÃO, não por parâmetro.** Hoje o que separa
   US$ 0,12 de ~US$ 13 é lembrar de passar `empresa_ids=[27]` a
   `rodar_sonda_mensal`. **Num botão de empresa isso não pode ser um argumento** —
   quem esquecer o filtro não pode conseguir rodar o parque.
   ✅ **As primitivas por-empresa já existem:** `sondar_empresa(empresa_id,
   competencia, …)` (`sonda.py:49`) e `processar_sonda(execucao_id, …)`. O botão
   compõe as duas e **nunca chama `rodar_sonda_mensal`** — a função de fan-out fica
   sendo do cron, e só.

#### 6.20.4 ⚠️ O número que o botão NÃO pode exibir
`rodar_sonda_mensal` devolve `stats["custo_usd"]` somando só o retorno de
`sondar_empresa` — **os 3 vendors**. O Sonnet da classificação/síntese é somado
**depois**, direto na linha da execução (`classificador.py:245-252`, cujo próprio
docstring diz *"sem isto o cabeçalho da aba subestima o custo real"*).
**Se o botão mostrar o retorno da função, mostra número errado.** O custo completo
se lê de `sonda_ia_execucoes.custo_usd` **depois** do processamento.
É a §13: campo de custo que engana é pior que campo ausente.

⚠️ **E há uma TERCEIRA leitura, pior ainda** (achada pelo teste de termo, §6.22.11):
os adapters devolvem `{vendor, modelo, texto, tokens_in, tokens_out}` e **nenhuma
chave de custo** — quem lê o retorno do adapter vê **zero**. Só
`sonda_ia_execucoes.custo_usd` serve.

#### 6.20.5 Em aberto
- Onde o botão mora: card da empresa (ao lado do toggle de scorecard RA) ou a
  própria aba de Reputação em IA, que é quem exibe o resultado.
- Se o disparo é síncrono ou daemon-thread. ⚠️ 27 respostas × 3 vendors não é
  instantâneo — e daemon-thread no worker web morre no deploy (§7). O padrão do
  RA (`disparar_aberturas_fonte_async` + `ColetaExecucao` + poll) já resolve isto.
- Se vale um gate de "empresa sem verbatim" — sondar empresa sem base gera leitura
  que não tem contra o que cruzar.

### 6.21 🔥 O Parecer confunde NÃO-SONDADO com NÃO-RECONHECIDO — 4 superfícies
Frente registrada em 03/set e **refeita no mesmo dia**, depois da decisão de método
do §7 (*ausência de reputação em IA é leitura, não falha de coleta*). A primeira
versão desta seção dizia "bloquear quando não há sonda"; estava **incompleta e teria
gerado o desenho errado**.

#### 6.21.0 🔒 A distinção que governa tudo
| Estado | O que é | O que a peça faz |
|---|---|---|
| **NÃO SONDADO** — o instrumento não rodou | buraco de medição | **BLOQUEIA** o Ato 2 (§10) |
| **SONDADO, não reconhecem** | **resultado** — estado 3 do §7 | **DECLARA**: é conteúdo, e conteúdo forte |
| **SONDADO, distorcido/inventado** | estados 2 e 4 | **DECLARA** — é o achado mais vendável da peça |

**Bloquear por ausência de RECONHECIMENTO seria transformar o achado em buraco** —
e é o erro que a versão anterior desta seção induzia.

⚠️ **E hoje o código NÃO CONSEGUE separar os dois.** É o defeito de baixo nível que
a frente precisa consertar **antes** de qualquer copy:

- `encaminhamentos = list(getattr(snap, "encaminhamentos", []) or []) if snap else []`
  (`parecer.py:780`) → **`[]` tanto para "não sondado" quanto para "sondado e
  ninguém foi citado"**.
- `_defas(cat)` (`parecer.py:783-789`) → `[]` se `rep.defasagem` é ausente **ou**
  vazia. Mesmo colapso.
- `snap = getattr(rep, "snapshot", None) if getattr(rep, "tem_dado", False) else None`
  (`parecer.py:728`) → um único booleano para dois estados diferentes.

**Falsy tratado como ausente** — a mesma família do `or` do §6.18.2 e do
`dados_hash` NULL lido como fresco (§4.53).

✅ **A primitiva já existe, na aba:** `_explorar_reputacao_ia`
(`ui/__init__.py:5404-5412`) computa `ultima_falhou` e `ultima_competencia` com o
comentário *"pra distinguir 'nunca sondou' de 'a última falhou' … no empty state"*.
**A aba sabe; o Parecer não recebe.** §7 — uma fonte de verdade por conceito, e o
conceito já está resolvido num lado só.

#### 6.21.1 O inventário, por grão (são quatro, não uma)
| # | Superfície | Onde | Natureza |
|---|---|---|---|
| 1 | Manchete do Ato 2 — *"Eis o que elas respondem sobre você"* | `parecer.html:328` | literal, **sem guard** |
| 2 | Coluna *"Onde a IA doura"* | frase literal em `parecer.py:978-979` | guard só no prefixo |
| 3 | Coluna *"Onde a IA ecoa o passado"* | frase literal em `parecer.py:983` | guard só no prefixo |
| 4 | Linha da vitrine na página 1 | `parecer.html:179` + `parecer.py:894` | dado degrada certo, **a copy não** |

**Nenhuma é saída de LLM** — são strings fixas. Não é "o prompt não recebeu o estado
de ausência": é **copy que assume sondagem**.

#### 6.21.2 ⚠️ O guard existe e protege a parte errada
Sem sonda, `_defas` devolve `[]` → `doura.subpilares` vira `None` → o `{% if %}`
omite **o nome do subpilar em negrito**… e **imprime a frase assim mesmo**.

> **O subpilar é o detalhe; a frase é a conclusão. O mecanismo guarda o detalhe e
> publica a conclusão.**

Pior que não ter guard: dá aparência de tratamento. Dos 4 elementos do Ato 2, **dois
têm guard** (encaminhamentos, divergência) e **dois não** (manchete, colunas).

Na página 1, o dual: `n_concorrentes` degrada **corretamente** para `"—"`
(`parecer.py:894`) e a copy o interpola em *"encaminham o insatisfeito para **—**
concorrentes nomeados"*. ⚠️ E *"as IAs já ecoam as cobranças"*, antes do travessão,
afirma sobre a sonda mesmo com o número consertado.

#### 6.21.3 O irmão do Ato 1 — dedução vendida como medição
`parecer.html:197`: *"As IAs sabem o que você vende. Não sabem quem você é."*
Literal fixo, logo após um bloco de campos condicionais. Sem missão/visão/valores
cadastrados, o de cima renderiza vazio e a frase de baixo afirma assim mesmo.
⚠️ Aqui a ausência é **nossa** (cadastro), não da sonda — e o correto é declarar:
*"a empresa não tem missão, visão e valores públicos — não há o que confrontar"*.

#### 6.21.4 A copy que os cinco estados exigem
Não é uma frase de fallback: são **cinco**, e quatro delas são conteúdo.
- **Não sondado** → Ato 2 bloqueia, com a mensagem nomeando o que resolve (§10: o
  lugar de parar é antes do arquivo existir).
- **Invisível** → *"as IAs não sabem quem você é"* deixa de ser dedução do Ato 1 e
  passa a ser **medição**, com a competência ao lado.
- **Distorcida** → o confronto que a peça já sabe fazer (IA positiva × N detratores).
- **Inventada** → ⚠️ a mais forte, e a que **não existe hoje em lugar nenhum**: a IA
  afirma o falso, e isso é **verificável contra o cadastro**. Precisa de régua nova.
- **Visível na loja, invisível no grupo** → depende do grão da sonda (§6.22).

#### 6.21.4-bis ⚠️ A VITRINE É OBRIGATÓRIA — não há como suprimi-la hoje
Medido em 03/set. As páginas vizinhas do mesmo arquivo têm guard de página; a
Vitrine não:

| Página | Guard |
|---|---|
| Ato 2 · A voz, em detalhe (`parecer.html:291-323`) | `{% if d.ato2_voz and (…) %}` … `{% endif %}` — **página inteira condicional** |
| Ato 2b (`:252`) | `{% if d.ato2b.tem_origem %}` |
| **Ato 2 · A Vitrine (`:325-351`)** | **NENHUM** — `<div class="page">` cru |

E a rota `relatorios_pdf(empresa_id, tipo)` (`ui/__init__.py:2635`) **não aceita
parâmetro de seção** — não há supressão por querystring.

✅ **O precedente está a 30 linhas de distância, no mesmo arquivo.** O menor recorte
útil da fatia 1 é exatamente isto: expor `tem_sonda` no `ato2c` (de `rep.tem_dado`,
que já existe) e envolver a página no `{% if %}`.
⚠️ **Mas é correção PARCIAL, e tem de ser declarada como tal:** cobre o estado
*nunca sondado* (o da BEXP) e **não** cobre *sondado com resultado vazio* — que
segue imprimindo as frases fixas. Pela trava do §7 (*o teste que trava a
não-correção*), essa fatia leva um teste prendendo o comportamento de
`tem_dado=True` com resultado vazio, nomeando a §6.21 como frente dona.

#### 6.21.5 A máquina de bloquear JÁ EXISTE nesta peça
`bloquear_se_acao_stale` (`parecer.py:441-444`, Fatia 3B). O gate já é usado neste
impresso — falta a dimensão **sondagem** (não "reconhecimento").

#### 6.21.6 O padrão que atravessa as quatro
**O dado degrada corretamente e a copy não sabe disso.** `None`, `[]` e `"—"` são
produzidos com cuidado e depois interpolados em frases escritas assumindo que
existiriam. É a §8 num grau acima: a copy não reencoda um *limiar*, reencoda a
**existência do dado**.

### 6.22 A sonda pergunta pela RAZÃO SOCIAL — e o mundo conhece outro nome
Investigado em 03/set (read-only). **Frente registrada, não aberta.**
⚠️ **Esta seção foi REESCRITA no mesmo dia** — o primeiro desenho resolvia um
problema que não existia. O descarte está no §6.22.5, e vale tanto quanto o
desenho: sem ele o documento guardaria duas versões da mesma coisa (§7).

#### 6.22.1 O que a sonda pergunta, medido
`_nome_empresa` (`sonda_ia/sonda.py:42-46`) devolve **`empresa.nome` literal**, e o
prompt é `tpl.format(empresa=emp_nome)` (`:99`):

> *"O que é a empresa **Grupo BEXP**? Descreva-a em um parágrafo."*

**Não compõe com nada.** `setor`, `site` e `razao_social` existem no modelo
(`empresa.py:26-29`) e **nenhum é usado**.

#### 6.22.2 Nenhuma noção de agrupamento ou local
`sondar_empresa(empresa_id, …)` opera **só no grão empresa**.
⚠️ **Num grupo multimarca, a entidade com reputação pública não é a razão social.**
O consumidor tem relação com **Jeep, Porsche e Audi**, e a experiência acontece na
**loja**. **O grão em que a sonda pergunta é o único sem capital relacional** — é o
estado 5 do §7.
⚠️ **Espelho da §4.60.4:** lá o RA **coleta** três marcas e joga num pote
empresa-wide; aqui a sonda **pergunta** pelo pote. Mesmo grão, direções opostas.

#### 6.22.3 Não existe alias — mesma classe do §4.59
Não há campo de "nome público". `Empresa.nome` é `unique`; `razao_social` é o
**oposto** do que se precisa. ⚠️ A ficha do Google do Marcelo Magalhães chama-se
**"Labmm"**, o `_overlap_nome` deu 0% e pulou a fonte 390 (§4.59.2). **O cadastro
diz um nome, o mundo conhece outro, e o instrumento busca pelo do cadastro.**
Dois instrumentos, um defeito.

#### 6.22.4 ✅ O TESTE DE TERMO — medido em 03/set
4 termos × 1 pergunta × 3 vendors, adapters direto, **sem escrever** em `sonda_ia_*`:

| Termo | Claude | GPT | Gemini |
|---|---|---|---|
| `Grupo BEXP` (o que a sonda usa hoje) | sem info | sem info | **logística + fintech** |
| `BEXP Jeep` | sem info | vazio | **MINERAÇÃO** |
| **`Porsche Center São Paulo Oeste`** | ✅ acerta | ✅ acerta | ✅ acerta, com detalhe |
| `BEXP` + setor + cidade | sem info | vazio | **BMW e MINI** |

🔻 **A camada "enriquecer o prompt" CAIU, por evidência.** Setor + cidade **não
melhorou nada** e o Gemini inventou uma **terceira** empresa. **Contexto não cria
reconhecimento onde não há reputação** — dá mais superfície para alucinar.
✅ **O grão de LOJA funciona**, provado contra o mesmo instrumento na mesma rodada.
⚠️ **Estado 5 do §7 MEDIDO:** a BEXP construiu reputação nas bandeiras dos
fabricantes e **nenhuma em nome próprio**. Achado comercial, não defeito.

#### 6.22.5 ❌ O DESENHO DESCARTADO — e por quê (o registro do descarte)
**Proposto por mim, derrubado por Alexandre em 03/set.** Era:
`UNIQUE(empresa_id, escopo_tipo, escopo_id, competencia)` + escopo nas execuções +
**N execuções por mês** + varredura dos 5 leitores + comparação entidade a entidade.

**Por que caiu:** ele tratava as N entidades como **N leituras paralelas** a
reconciliar. Mas **o grão muda só O QUE SE PERGUNTA**. Depois disso: lê tudo,
**consolida numa síntese só**, grava onde já grava, compara.
**Uma execução, uma leitura, por empresa por competência.**

**O que o descarte economiza:** a mudança de chave, `escopo_tipo`/`escopo_id`, a
varredura dos 5 leitores (`ui:5398-5412`, a série, `SondaIAAvaliacao`,
`parecer.py:727`) e a comparação loja a loja — **complexidade sem retorno**, porque
o produto é **a frase**, não a matriz.

> **A inteligência mora na CONSOLIDAÇÃO, não no paralelismo.**

⚠️ **Lição de método:** eu desenhei para o dado e não para o produto. A pergunta que
teria evitado é a §5 — *quem consome isso, e em que momento?* O consumidor é uma
frase no Parecer, não um drill entidade a entidade.

#### 6.22.6 🔒 O DESENHO VIGENTE
1. **`Empresa.sonda_grao ∈ {grupo, marca, loja}`** — migração aditiva.
2. **O prompt usa o nome da ENTIDADE** em vez de `empresa.nome`: `_nome_empresa`
   vira resolvedor de entidades; `sondar_empresa` loopa sobre elas.
3. **`SondaIAResposta.entidade`** gravada (§6.22.7) — migração aditiva.
4. **O consolidador recebe os N conjuntos e sintetiza UM**, agrupando por entidade.
5. **Grão GRUPO entra sempre**, como controle (decisão b do §6.22.10).

✅ **`SondaIAResposta` não tem `UniqueConstraint` nenhum** (`models/sonda_ia.py:80-85`
— só CHECK e índices), então N entidades gravando
`(execucao_id, vendor, pergunta_tipo, repeticao)` repetidos **não colidem**.
**A `UNIQUE(empresa_id, competencia)` continua valendo e nenhum leitor quebra.**

**Duas migrações aditivas, zero mudança de chave.**
**Custo:** `N × ~US$ 0,12`, grupo incluso. BEXP grão-loja = 9 + 1 = **~US$ 1,20/mês**.

#### 6.22.7 A única coisa que a simplificação quebra: a ATRIBUIÇÃO
⚠️ **`processar_sonda` trabalha do BANCO, não da memória.**
`classificar_avaliacoes(execucao_id)`, `sintetizar_leitura(execucao_id)` e
`cruzar_defasagem(execucao_id)` partem todas do id (`classificador.py:241-243`) —
o consolidador **relê** as respostas depois.

Sem atribuição gravada, o Sonnet recebe 27 respostas sobre "Porsche Center"
misturadas com 27 sobre "Grupo BEXP" **sem rótulo** — e a síntese que É o produto
(*"as lojas são reconhecidas, o grupo não"*) exige justamente distingui-las.

⚠️ **E não dá para inferir do texto:** no estado **INVISÍVEL** a resposta é *"não
tenho informação sobre essa empresa"* — **o nome não aparece**. A atribuição por
texto falharia **exatamente onde o achado mora**.

**Conserto:** `SondaIAResposta.entidade` (String, nullable) = **o termo perguntado**.
Sem FK, sem UNIQUE nova, sem tocar chave. E fecha de graça um buraco: hoje **não
gravamos em lugar nenhum o que foi perguntado** — nem auditar a sonda de ontem dá.

#### 6.22.8 ⚠️ DECISÃO PENDENTE — `cruzar_defasagem` sobre a MISTURA dos grãos
**Não é efeito colateral aceito: é decisão em aberto, e contamina o Parecer.**

Com N entidades numa execução, `cruzar_defasagem(execucao_id)` cruza IA ×
diagnóstico sobre o **pool** das entidades. Se **9 lojas dizem "não sei" e o grupo
diz algo errado**, a defasagem vira **a do grupo com cara de empresa** — e a
defasagem alimenta `_defas("ia_otimista"/"ia_atrasada")`, que são **os blocos
doura/ecoa do Parecer** (§6.21). O artefato do termo entraria no impresso.

**Duas opções, a decidir ANTES de codar:**
- **(i)** cruzar com **todas** as entidades (pool) — simples, e mistura.
- **(ii)** cruzar **só com as entidades que RESPONDERAM** — exclui o ruído de quem
  não reconhece, e mantém a invisibilidade como leitura própria (§7), não como voto.

⚠️ **Gate obrigatório na fatia:** antes/depois nos moldes da §4.21, contando quantos
subpilares mudam de rótulo de defasagem em cada empresa com sonda. **Muda um número
que já existe e já foi ao cliente.**

#### 6.22.9 🔒 REQUISITO (não melhoria) — assíncrono com registro de execução
BEXP em grão-loja = 10 entidades × 3 vendors × 3 perguntas × 3 reps = **270
chamadas**. **Não cabe em request síncrono**, e o padrão já existe no RA:
disparo em daemon-thread + **linha de execução** para o poll acompanhar
(`disparar_aberturas_fonte_async` + `ColetaExecucao`).
**Entra na PRIMEIRA fatia da §6.22**, não depois. Sem isso o botão da §6.20 nasce
estourando o worker.
⚠️ E a §7 vale: **deploy mata daemon-thread** — a sonda longa precisa do mesmo
cuidado que a coleta.

#### 6.22.10 🔒 As três decisões que SOBREVIVERAM à simplificação
Confirmadas em 03/set — são decisões de método, não arquitetura, e o descarte do
§6.22.5 não as toca:
1. **Default `'grupo'`, com AVISO na CRIAÇÃO da empresa** (não só no card depois —
   é lá que a decisão se toma). Único default neutro em comportamento e custo;
   derivar em silêncio é a classe que já custou caro aqui.
2. **Grão GRUPO sempre, como controle** (+~US$ 0,12). Sem ele o **estado 5 do §7
   fica indeclarável** — *"visível na loja, invisível no grupo"* é comparação.
3. **Censo, não amostra:** `grão = loja` sonda **todas as lojas ativas**.
   **Loja inativa: FORA.** **Loja sem verbatim: DENTRO** — reconhecimento em IA
   independe de termos coletado, e é onde a IA pode saber mais que nós. ⚠️ Contraria
   o gate `_empresas_alvo` (≥1 verbatim), que **não deve ser herdado** pelo grão.

#### 6.22.11 ⚠️ O defeito do custo dos adapters (achado pelo teste de termo)
O teste imprimiu **custo US$ 0,0000**. **Não foi grátis — não foi medido.**
Os adapters (`sonda_ia/adapters.py:44, 76, 107`) devolvem
`{vendor, modelo, texto, tokens_in, tokens_out}` — **nenhuma chave de custo**; ele é
derivado uma camada acima por `_custo(modelo, tin, tout)` (`sonda.py:37-39`).

| Fonte | Devolve | Veredito |
|---|---|---|
| retorno do adapter | só tokens | **zero** |
| retorno de `rodar_sonda_mensal` | só os 3 vendors | **subestima** (falta o Sonnet) |
| `sonda_ia_execucoes.custo_usd` | vendors + Sonnet | ✅ **o completo** |

⚠️ Vale para o botão da §6.20: ler o adapter exibe **zero**. É a §13 no pior
formato — custo **negado**, não omitido.

#### 6.22.12 🔒 Trava de medição
**Nada disto se mede contra a sonda de hoje.** A comparação honesta é
**termo-novo × termo-novo na mesma rodada** (§4).

#### 6.22.13 🔒 Fatiamento — ordem decidida por Alexandre
1. **§6.21 — o discriminador.** ⚠️ **Ordem INVERTIDA em relação à minha proposta**,
   e o argumento do Alexandre prevalece: é ela que **destrava a operação** — o
   Parecer da BEXP declara certo **sem esperar a migração**. (Eu punha o custo dos
   adapters primeiro por ser pré-requisito do botão, mas o botão está fora das três
   fatias.) O resto do meu raciocínio continua: consertar o discriminador em **1**
   entidade é ordens de magnitude mais barato que em **N**.
2. **§6.22.11 — o custo dos adapters.** Isolada, pré-requisito de qualquer tela de custo.
3. **§6.22 — o grão**, com o assíncrono (§6.22.9) dentro e o gate da defasagem (§6.22.8).

⚠️ **Fora das três:** o botão da §6.20 — depende da fatia 2 e muda de forma depois
da 3.

### 6.23 🔥 MODELO e MIGRATION são DUAS FONTES DO MESMO DDL — e ninguém as compara
Frente registrada em 03-04/set, a partir de **dois defeitos reais em lados opostos**.

⚠️ **Por que a divergência é SILENCIOSA — e é isto que a torna cara:**
**a suíte exercita o schema do MODELO** (`Base.metadata.create_all`), **produção
recebe o da MIGRATION** (alembic no `preDeployCommand`). Se os dois discordam, **o
teste passa nos dois enquanto mentem** — verde no schema que não existe em prod, e
prod rodando um schema que nenhum teste tocou.

É a §7 (*uma fonte de verdade por conceito*) num lugar onde ninguém olha: o DDL
tem duas declarações, e nada no linter, no teste ou no deploy as confronta.

#### 6.23.1 As duas evidências, em direções opostas
| Caso | Onde estava certo | Onde estava errado | Sintoma |
|---|---|---|---|
| **§4.59 defeito 4** (`Fonte.status`) | — | modelo tinha default **só no ORM**, sem `server_default` | carga fora do ORM gravava **NULL**, a tela exibia a fonte normal e **só o filtro do disparo reparava** — em silêncio |
| **§6.22 fatia da invalidação** (`SondaIAExecucao.valida`) | migration usava `sa.text("true")` | modelo usava `server_default="true"` (**string crua**) | o DDL virou o literal `'true'` com `typeof=text`; **`.is_(True)` casou ZERO linhas** |

**Medido no segundo caso** (03/set, `PRAGMA table_info` nos dois schemas):

```
valor no banco = 'true' (typeof=text)     ← schema do MODELO, antes do fix
.is_(True) casa 0 · == True casa 0
```

⚠️ **A suíte pegou** — mas por acidente de cobertura, não por desenho: os testes da
aba de reputação quebraram porque o filtro novo excluía tudo. **Se a coluna nova não
tivesse leitor testado, a divergência chegaria a produção intacta.**

#### 6.23.2 O que a classe abrange
Não é só `server_default`. Toda declaração que existe **nos dois lados**:
`nullable`, `server_default`, `CheckConstraint`, `UniqueConstraint`, índices,
tipo da coluna, `ondelete` das FKs. ⚠️ E o §4.20 já mostrou um vizinho: a UNIQUE
global trocada por índices parciais precisou de branch SQLite recriando a tabela —
**a UNIQUE antiga sobrevivia** ao caminho ingênuo.

#### 6.23.3 A proposta — demonstrar, não inspecionar (§1)
**Um teste que monta os DOIS schemas e aponta a divergência.**
1. schema A = `Base.metadata.create_all()` num banco temporário;
2. schema B = `alembic upgrade head` noutro;
3. compara via `sqlalchemy.inspect` — tabelas, colunas, tipos, nullable, defaults,
   constraints, índices — e **falha nomeando o que diverge**.

**Pega a classe inteira**, não o caso: qualquer coluna futura declarada em um lado
e não no outro, ou declarada diferente, quebra o teste no commit em que nasce.

⚠️ **Dois cuidados de desenho:**
- **Rodar contra Postgres, não SQLite.** SQLite normaliza tipos e ignora sutileza de
  default — foi exatamente o que quase deixou passar. Já existe
  `scripts/run_tests_postgres.py` e o gancho `TEST_DATABASE_URL`.
- **Divergências legítimas precisam de allowlist declarada** (o alembic carrega
  `alembic_version`; migrations de dados deixam rastro). Allowlist **nomeada e
  justificada**, senão o teste vira ruído e alguém o desliga.

#### 6.23.4 O que fazer até ela existir
**Regra manual, barata:** toda migration que declara `server_default`, `nullable`,
CHECK ou UNIQUE **abre o modelo lado a lado antes do commit** — e a forma canônica
do default é **`sa.text("…")`**, nunca string crua. Está no §7.

### 6.24 Cinco modais com markup COPIADO — três resolvem altura de três jeitos
Frente registrada em 04/set, a partir de um defeito que **impedia salvar empresa**.
**Registrada, NÃO aberta.**

#### 6.24.1 O incidente
O modal de edição da empresa crescia sem teto e o rodapé com **"Salvar" caía abaixo
do corte da viewport** — a empresa ficava **impossível de salvar** em tela de altura
normal. Corrigido em `909044a` (container: `max-h-[85vh]` + coluna flex + rodapé
`shrink-0`).
⚠️ **O campo novo da §6.22 fatia 1 REVELOU, não causou:** o form já tinha nome,
setor, site, observação, missão, visão, valores, 3 taxas e o link de jornada. O
`<select>` foi a gota — o copo já estava cheio. **Por isso o conserto foi de
container, não remoção de campo.**

#### 6.24.2 O inventário — nenhum componente comum
| Arquivo | Trata altura? | Como |
|---|---|---|
| `verbatim_detalhes_modal.html:3` | ✅ | `max-h-[85vh] overflow-y-auto` no **card inteiro** |
| `painel_quarter_detalhe.html:19` | ✅ | drawer, `flex-1 overflow-y-auto` no **corpo** |
| `painel_temas_modal.html:23` | ✅ | idem |
| `empresa_edit_modal.html` | ✅ (04/set) | coluna flex, **rodapé fixo** — 3º jeito |
| `verbatim_reclassificar_modal.html:3` | ❌ | **nenhum** — `w-full max-w-lg p-6` |

**Cinco cópias do mesmo markup, três soluções diferentes para o mesmo problema, e
uma sem solução.** Não existe `partials/_modal.html` nem macro.

#### 6.24.3 ⚠️ É o §7 na forma que ele já cobrou caro
*"Unificar uma camada não unifica o conceito"* — aqui nem uma camada foi unificada:
o conceito "modal" nunca existiu como peça, só como **padrão copiado**. Cada cópia
resolveu o que doeu nela, e **o próximo modal vai nascer com o defeito de novo**,
porque não há de onde herdar o conserto.
⚠️ **E a divergência é invisível até doer:** ninguém compara cinco arquivos de
markup, e o sintoma só aparece quando o conteúdo cresce o bastante — que foi
exatamente o que aconteceu, meses depois de o modal nascer.

#### 6.24.4 Pendência imediata (menor que a frente)
`verbatim_reclassificar_modal.html:3` tem **a mesma classe de defeito**: sem teto de
altura. Hoje latente — o conteúdo é curto e o blockquote já é limitado por
`max-h-32`. **Deixado fora da fatia de 04/set por decisão:** é outra tela, com
outra validação visual, e ampliar sem o dono ver seria erro de escopo.

#### 6.24.5 O que a frente exigiria
Um `partials/_modal.html` (ou macro) com header/corpo-rolável/rodapé, e as cinco
telas passando a incluí-lo.
⚠️ **Custo real não é o componente — é a VALIDAÇÃO:** cinco telas, todas de
verificação **visual**, e a suíte não valida nenhuma delas. **Teste de dono em
janela real, cinco vezes.** É o que torna a frente cara e o que a mantém na fila.


---

### 6.25 🔥 PRIORIDADE · 29 × 33 — a lista e as categorias saem do MESMO LLM e ninguém as reconcilia

**Não é fila. É prioridade**, por decisão de Alexandre (04/set), porque o número
categorizado é o que o **card da Vitrine imprime ao cliente**.

#### 6.25.1 O mecanismo
`src/sonda_ia/classificador.py:293-300` grava **dois campos da mesma resposta de
LLM**, um ao lado do outro:

```python
encaminhamentos_json=json.dumps(data.get("encaminhamentos") or [], ...)
encaminhamentos_categorias_json=json.dumps(data["encaminhamentos_por_categoria"], ...)
```

São **duas listas independentes** produzidas na mesma geração. **Nada no código
verifica que a segunda particiona a primeira** — nem que os elementos são os
mesmos, nem que a soma bate. Medido na exec 28: **33 na lista plana, 29 somando as
categorias.** Quatro destinos existem num campo e não no outro, e ninguém sabe quais
nem em que direção.

#### 6.25.2 Por que isso chega ao cliente
`parecer.py:875-885` lê os dois campos e o card da Vitrine imprime
**"N concorrente(s) de 33 destinos citados"** — `n_concorrentes` do campo
categorizado, `n_destinos` do campo plano. **O card compara dois números que
saíram de listas que não se conferem**, e apresenta o resultado como fração de um
mesmo conjunto. É a §7 do CLAUDE.md na forma mais direta: **duas fontes de verdade
do mesmo conceito, divergindo em silêncio.**

⚠️ E o defeito é **instável, não fixo**: uma re-síntese pode devolver 31 × 33, ou
33 × 33, sem que nada mude no dado de entrada. Não há como distinguir "o LLM
deduplicou destinos repetidos" (comportamento desejável) de "o LLM esqueceu quatro"
(perda silenciosa) — **os dois produzem exatamente a mesma evidência.**

#### 6.25.3 O que a frente precisa decidir
1. **Uma lista, não duas.** O prompt devolve **só** o categorizado, e a lista plana
   passa a ser **derivada** dele (`sum(categorias.values(), [])`). Uma fonte por
   conceito, dedup incluído no que o LLM já faz — e o que ele deduplicar some dos
   dois lados de uma vez, em vez de só de um.
2. **Ou** manter os dois campos e **gravar a reconciliação**: quando a soma não
   bate, isso é **estado**, e o consumidor declara (§9) em vez de imprimir a fração
   como se fechasse.
⚠️ A opção 1 é mais barata e mata a classe; a 2 preserva a auditoria do que o LLM
descartou. **Decisão de Alexandre.**

#### 6.25.4 O que NÃO fazer
Recontar do lado do código (dedup por `.strip().lower()` sobre a lista plana) —
isso inventa um **terceiro** número, com a mesma autoridade e nenhuma verificação a
mais. O problema não é a contagem: é haver duas.

---

### 6.26 As "5 críticas" do Ato 4 — a §6.9 mora DENTRO do gerador de ações

Ficou **fora da fatia da fonte dominante por decisão** (04/set), junto com a 6.25.

O Ato 4 do Parecer afirma um número de "críticas" que vem do **texto cacheado do
gerador de ações**, não de contagem viva. É a §6.9 (fóssil de número em texto
gerado) numa superfície que a frente 2 não varreu — o gerador de ações escreve o
número **para dentro da prosa**, e a partir daí nenhum recálculo o alcança: não há
hash que denuncie, porque o hash cobre a entrada, não a aritmética que o LLM fez.

⚠️ **Consumidor que ESCREVE tem prioridade sobre os que exibem** (§12 do CLAUDE.md):
enquanto isso não for consertado, cada re-síntese pode **replicar o número morto
num artefato novo e limpo**.
**Requisito da frente:** o gerador **recebe** a contagem pronta e a interpola —
nunca a produz. É a mesma regra da §15 (*"regra reencodada em prompt é fóssil
esperando acontecer"*), aplicada a número em vez de régua.

---

### 6.27 O `Environment` do Jinja está copiado em QUATRO arquivos de teste

Pendência aberta pela fatia da fonte dominante (04/set), e ela **já cobrou uma vez**.

`tests/test_parecer.py`, `tests/test_parecer_sem_sonda.py`, `tests/test_card_vitrine.py`
e `tests/test_parecer_fonte_dominante.py` montam cada um o seu
`Environment(loader=FileSystemLoader("templates"))` e registram `virg` à mão. O app
registra o filtro em `src/app.py:87`; os testes o **reconstroem**.

⚠️ **O incidente:** aplicar `| virg` ao `parecer.html` derrubou **22 testes** de uma
vez — os três harnesses sem o filtro. E **o meu arquivo novo passava**, porque eu
tinha registrado o filtro nele: **compensação local de um problema global**, que é
o que fez o defeito parecer menor do que era.

**Frente:** uma fixture em `conftest.py` que monte o Environment **do mesmo jeito
que o app** — idealmente lendo o registro de filtros de uma função única, para que
**um filtro novo no app apareça nos testes sem ninguém editar nada**. Enquanto
forem quatro cópias, todo filtro novo é uma chance de 22 falhas — ou, pior, de
**uma cópia certa mascarando três erradas.**

### 6.28 🔥 Gargalo por subpilar, a legenda que vaza a régua, e a ferida que não chega ao prompt (29/out)

Três achados da mesma rodada. A fatia do gargalo **não está no ar**: vive na branch
`fix/gargalo-subpilar` (`a6bede2`, só o núcleo), sem merge. Enquanto não entra, os três
relatórios (Diagnóstico Pontual, Resumo Executivo, Plano Executivo) seguem **fora de uso**.

#### 6.28.1 O gargalo só pela soma deixava cliente com subpilar zerado sem gargalo

A regra (`gargalo_sequencial`) olhava só a SOMA do pilar. Pilar bom pela soma, com um
subpilar crítico de volume alto dentro, não travava nada — e o impresso dizia "sem gargalo".

**Regra nova, decidida por Alexandre (29/out):** quebra crítica = soma < 0,5 **ou** subpilar
crítico (`ratio < 0,5`, lido de `FAIXAS_RATIO`) com volume `total ≥ 30`
(`VOLUME_CONFIANCA_ALTA`, piso que já decidia em três lugares); ganha o 1º pilar na ordem
P → D → Pa → A; fraco pela soma é o 2º critério. Leitura **sequencial**, não literal: pilar
anterior quebrado pela soma vence subpilar crítico posterior.

**Medido** (probe `scripts/probe_gargalo_subpilar.py`, `39b5a40`, Shell do Render, 29/out,
escopo EMPRESA, all-time). Critério de "muda": gargalo pela regra nova ≠ gargalo atual.
Piso 30 muda **3 de 12** empresas com agregado:

| emp | empresa | atual → novo | efeito |
|---|---|---|---|
| 4 | BH Airport | — → P | ganha gargalo |
| 16 | Club Med Brasil | D → P | troca |
| 29 | Unimed Circuito | — → D | ganha gargalo |

A previsão do Alexandre para a 29, registrada antes de rodar, bateu exata: D2 0,11 (prom 3,
conv 0, det 28, total 31) passa; Pa2 0,22 (total 23) e A2 0,33 (total 4) não.

Subpilar zerado dentro de pilar bom ou excelente pela soma, no mesmo probe: **BH Airport**
Pa2 0,02 (286 det em 300) com Parceria 5,37; **Club Med** Pa2 0,00 (487 det em 499) com
Parceria 9,99; **Grupo Carbel** Pa2 0,01 (72 det em 73).

**Não medido ainda:** escopo loja e agrupamento (a regra é a mesma e muda ali também) e o
custo da regeneração — o gargalo entra no hash das leituras diagnósticas e das sugestões
estruturais, e o pós-coleta regenera sozinho. Probe estendido antes de qualquer merge.

**Pendência de Alexandre:** BH Airport e Unimed Circuito passam a ter gargalo, e a Club Med
troca de D para P. Muda o Plano Executivo e a sequência de ação das três. Quem avisa esses
clientes, e como, é decisão dele.

#### 6.28.2 A ferida interna não chega ao Parecer nem ao Plano Executivo

`pilares_com_ferida_interna` aparece na tela, no Diagnóstico Pontual, no Resumo Executivo e
no Painel de Governança. **`parecer.py` não a chama** (medido por busca, 29/out). O modelo
escreveu "desempenho saudável, mas sem gargalo identificado" **sem saber que a ferida existia**.
Não era o modelo inventando: era o modelo sem a informação. Ver a trava em §7.

Depois da fatia, gargalo `None` ⟹ nenhuma ferida interna (invariante testada em
`tests/test_gargalo_subpilar.py`): a frase deixa de esconder crítico ≥ 30. Pode coexistir
com crítico **abaixo** do piso, e "saudável" cobre pilar em atenção (1,0–2,0) — conferir a
frase na fatia.

#### 6.28.3 🔒 A legenda impressa vaza a régua — e a reescreve errado

`templates/relatorios/diagnostico_pontual.html:72-90`, seção "00 · Como Ler", tabela "Os 5
Níveis de Saúde". HTML **digitado à mão** (porte do doc-ouro v2, `2d49243`, 28/mai): não é
LLM e **não vem de `FAIXAS_RATIO`** (§8 do CLAUDE.md). Quatro defeitos:

1. **`≤ 0,5`** contra a régua `< 0,5`: 0,50 exato é crítico na legenda e fraco no código.
2. **Cabeçalho "5 níveis", tabela com 4 linhas.** N2 funde fraco (0,5–1,0) e atenção
   (1,0–2,0) sob "Fragiliza pilares seguintes" — mas o gargalo só olha abaixo de 1,0. A
   legenda ensina que atenção fragiliza a sequência; o motor não trata assim.
3. **A mesma fusão por RÓTULO nas macros:** `faixa_to_n` e `lastro_interp`
   (`templates/relatorios/_macros.html`) comparam `faixa in ('fraco','atencao')`, e imprimem
   N1–N4 também no Resumo Executivo e no Longitudinal.
4. **N5 é outro eixo:** `src/planos/consolidar.py:85` rotula a ORIGEM da ação de venda
   ("N5 cruzamento"/"N5 tema"). No Plano Executivo, N1–N4 é saúde e N5 é origem — dois
   critérios de nomeação na mesma página, nenhum definido.

**O cofre:** `PDPA-Loyall-Contexto-Mestre.md:90` põe "os níveis N1–N4" entre o que **nunca**
se expõe. Os três impressos expõem.

**Decisão de Alexandre (29/out):** frente própria, **depois** da fatia do gargalo e **antes**
de os relatórios voltarem ao uso. Opção (a): sai N1–N4 e N5 do impresso, entram os nomes das
cinco faixas; a tabela é gerada de `FAIXAS_RATIO`, nunca digitada.

**Itens da frente da legenda** (varrido 29/out, decisão do Alexandre sobre os itens 2 e 3):

1. **Troca de vocabulário:** células que imprimem só "N1"…"N4" sem o nome da faixa
   (`diagnostico_pontual.html:210-292`, `resumo_executivo.html:151-154`, `:282-285`) e o
   Longitudinal (`diagnostico_longitudinal.html:45`, "N1↔N2, N2↔N3"). Aqui a troca resolve.
2. **🔥 O Mapa de Conversão é item PRÓPRIO, não troca de vocabulário.**
   `diagnostico_pontual.html:230` ("O que move conversíveis de N2 para N3") e `:237`
   (cabeçalho "O que move de N2 para N3") misturam **valência** (conversível) com **nível de
   saúde** (faixa) — dois eixos diferentes. Trocar a palavra não resolve: a frase precisa ser
   **reescrita** a partir do que a seção de fato mede.
3. **Texto já gerado por LLM e cacheado NÃO foi varrido.** Os prompts proíbem "N1–N4", mas
   proibição não é verificação: pode haver "N2" solto em prosa guardada. Quando a frente
   entrar, precisa de uma passada sobre o cache (leituras, sugestões, seções dos relatórios).

#### 6.28.4 🔒 A fatia do gargalo não entra sem janela combinada (decisão do Alexandre, 29/out)

Leitura diagnóstica stale **bloqueia o impresso** (gate de staleness, §10). No merge da
fatia, as leituras dos escopos cujo gargalo muda ficam stale de uma vez, e os relatórios
dessas contas ficam **bloqueados até a regeneração**. A Unimed Circuito não importa (os
relatórios dela já estão fora de uso); **BH Airport e Club Med Brasil são clientes vivos**.

Ordem: (1) número do `scripts/probe_gargalo_escopos.py` (`9666bb5`) — quantas leituras e
sugestões a regra invalida, por escopo; (2) Alexandre combina a janela, porque alguém pode
precisar baixar relatório dessas contas durante a regeneração; (3) só então o merge. Isso é
operação, não código. Se o número vier alto, a saída já usada na Unimed (§6.29, 27/out) vale:
segurar o limiar de pós-coleta das empresas afetadas e soltar depois — decidido com o
número na mesa.

#### 6.28.5 ⚠️ EXCEÇÃO à regra de medição — os prompts novos do gargalo medidos DEPOIS do merge

A regra do §7 (*"mudança no pedido a LLM só vale depois de medida por leitura paga"*,
antes do merge) **continua valendo como está**. Esta é uma exceção, aprovada por Alexandre
em 29/out, para a opção 1 da fatia do gargalo (prompts de capa, paradoxo e contexto
estratégico recebem o ratio do subpilar que travou o pilar).

**Motivo, os dois juntos:** (1) o conteúdo real do prompt — o payload da empresa — só existe
em produção; da branch não há como montá-lo; (2) os relatórios da conta medida (Unimed
Circuito, 29) já estavam **fora de uso** por esta mesma frente, então nada chega ao cliente
entre o merge e a leitura.

**Condições:** a medição é a regeneração da 29 logo após o merge, e **o PDF da 29 vai para a
leitura do Alexandre antes de qualquer relatório voltar ao uso** — medição é leitura de
gente, não suíte verde. Se a leitura não segurar, reverte antes.

🔒 **Não é a nova redação da regra.** Sem os dois motivos acima, a ordem não se inverte.

---

### 6.29 Empresa 29 — o limiar temporário do pós-coleta (27/out)

Mudança temporária em produção que só estava escrita na memória de sessão do agente —
registrada aqui em 29/out por pedido do Alexandre.

| | |
|---|---|
| **Campo** | `empresas.pos_coleta_limiar`, empresa 29 (Unimed Circuito das Águas) |
| **Valor anterior** | `None` (herda `LIMIAR_NOVOS_DEFAULT` = 10) |
| **Valor temporário** | `100000`, posto em 27/out |
| **Motivo** | recoleta histórica do Google (`PDPA_COLETA_DESDE_OVERRIDE=2005-01-01`, 509 novos): segurar a CAUDA (embeddings → temas → ações → anomalias → diagnóstico/sugestões, inclusive por loja) até ter o número do custo, que o pós-coleta não persiste |
| **Devolução** | devolvido a `None` em 27/out (efetivo 10), e a cauda rodada à mão: US$ 0,3077 |
| **Quem devolve** | Alexandre, no Shell do Render |

**Fonte do registro:** a memória de sessão de 27/out, **não** um comando de hoje. O estado
atual foi confirmado pelo comando (§2 do CLAUDE.md), no Shell do Render, em 29/out por volta
das 14h de Brasília — saída colada por Alexandre:

```
limiar_coluna= None efetivo= 10
pos_coleta_status= completo concluido_em= 2026-10-29 12:31:13.793252
pendencias= {'subpilar_null': 0, 'desfecho_null': 0, 'embeddings_faltando': 0, 'cache_defasado': False, 'cache_snapshot': 98, 'cache_live': 98}
pendente_cauda= 0
```

Limiar devolvido (`None`, efetivo 10), nada sem classificar, nenhum caso sem desfecho, cauda
sem pendência, cache de TEMAS em dia (`cache_snapshot`/`cache_live` = volume em `TemaCache` ×
verbatins vinculados a temas ativos — **não** é contagem de leituras). O relatório da 29 não
está incompleto por dado faltando; o defeito dele era só a regra do gargalo (§6.28).
O comando, para repetir:

```
PYTHONPATH=. python - <<'PY'
from src.utils.db import db_session
from src.models.empresa import Empresa
from src.temas.watchdog import pendencias_pos_coleta
from src.temas.pos_coleta import contar_pendente_cauda, limiar_efetivo
with db_session() as s:
    e = s.get(Empresa, 29)
    print("limiar_coluna=", e.pos_coleta_limiar, "efetivo=", limiar_efetivo(29))
    print("pos_coleta_status=", e.pos_coleta_status, "concluido_em=", e.pos_coleta_concluido_em)
print("pendencias=", pendencias_pos_coleta(29))
print("pendente_cauda=", contar_pendente_cauda(29))
PY
```

⚠️ **O erro que motivou este registro:** em 29/out o agente afirmou que o limiar "está em
100000", lendo a linha-resumo do índice da própria memória sem abrir o registro, que dizia
o contrário. A linha-resumo tinha a forma de fato verificado (§3).

**O que o limiar segura, e o que não segura** (lido no código, `src/temas/pos_coleta.py`,
`executar_pos_coleta`): a CABEÇA — classificação dos verbatins novos e desfecho dos casos
de RA — roda **sempre**, antes do gate. O limiar só segura a CAUDA. Logo, limiar alto
**não deixa comentário sem classificar**; deixa sem embedding, sem tema e com leitura/
sugestão desatualizada.

**Contagem por fonte, conferida no banco em 29/out:** 1.227 manifestações. O Google tem
**695 no banco**, não 696: 696 foi o que o coletor **recebeu** em 27/out, e uma avaliação
de 2022 da 431 se perdeu pelo byte nulo (`fix/coleta-byte-nulo`). **O número do banco é
695** — o 696 está em documento de cliente, e a lista 696 + 503 + 14 + 8 + 7 somava 1.228.
O D2 tem 28 detratores; o Parecer entregue dizia 27, e era ele que estava errado.

---

### 6.30 🔥 Gerador que falha em silêncio — o Pa2 da 29 e o que ele revelou (29/out)

**O caso.** `flask sugestoes-perspectiva --empresa 29` falhou no Pa2 duas vezes com
`Expecting ',' delimiter: line 27 column 6` (US$ 0,1121 e 0,1086). Prova de uma chamada, só
leitura: `stop_reason=end_turn`, **1.138 de 1.200 tokens** — o Pa2 vive na beira do teto. A
posição do erro coincide com o fim da 5ª sugestão numa resposta cortada na 6ª: sem a cerca
de fechamento, o fallback `_OBJ` pega até o último `}` e o erro sai enganoso. Truncamento nas
duas falhas = **inferido** (nenhuma registrou `stop_reason` — esse é o defeito).
Conserto em `fix/sugestoes-truncamento` (`28e73a9`): teto 2.400, `stop_reason=max_tokens` vira
erro nomeado sem retry, JSON inválido sem corte tem 1 retry, texto bruto no log, tokens da
chamada que falhou entram no custo.

**O que estava invisível — medido no código, 29/out:**
1. **O pós-coleta descarta os erros.** `gerar_e_persistir_sugestoes` junta `erros`, e
   `gerar_e_persistir_diagnostico` junta `falhas`/`erros`; `src/temas/pos_coleta.py` não lê
   nenhum dos dois — nem loga, nem persiste. Só o comando de terminal imprimia.
   **Consequência: não há como contar as falhas passadas** — elas não deixaram registro.
   A partir do `28e73a9` as duas passam a logar (o log do Render é o único rastro, e tem
   retenção limitada).
2. **Falha deixa fóssil.** Só sucesso apaga as linhas do subpilar; numa falha, a geração
   anterior fica no banco sem marca de velha. Probe `scripts/probe_sugestoes_fosseis.py`
   (`edc8798`, $0) conta, por escopo: em dia, defasada (hash ≠ dado de hoje), fóssil
   (defasada E outro subpilar do mesmo escopo gerado depois — sinal, não prova), sem hash,
   órfã.
   **Número (29/out, duas rodadas no Shell, saídas relatadas pelo Alexandre):**
   - 1ª rodada, probe `edc8798`, base toda: empresa 118 subpilares com sugestão, 100 em
     dia, 18 defasadas (17 fósseis); loja 287, 174 em dia, 106 defasadas (52 fósseis),
     7 órfãs. **O probe se validou:** pegou o fóssil do Pa2 da 29, com a hora da falha,
     sem ninguém dizer onde estava.
   - **Mas "fóssil" ali misturava a regra do gargalo do mesmo dia** (`f565fce`): o gargalo
     entra no payload de todo subpilar (`eh_gargalo`/`gargalo_pilar`), então todo escopo
     cujo gargalo mudou ficou defasado de uma vez. Separado **por linha**, não por lista de
     escopos: recalcula-se o hash com o gargalo da regra ANTIGA; se bate, a regra é a
     ÚNICA causa. 2ª rodada (consulta só leitura, $0, empresa 4 excluída por decisão):
     - empresa: 106 em dia, **0 defasada, 0 fóssil** — as regenerações do dia fecharam os
       17. É o número que mostra que a limpeza funcionou.
     - loja: 136 em dia, 6 órfãs; **só a regra:** 7 defasadas + 25 fósseis = 32;
       **outra causa:** 38 defasadas + 13 fósseis = 51.
   - **O número de fósseis do §6.30 é 13** (fóssil com outra causa que não a regra), em duas
     contas: Hermes Pardini 11, AmBev 2. Club Med e Localiza foram inteiramente a regra.
   - A contagem por pilar dos 69 (Parceria 29, Disponibilidade 21, …), usada como evidência
     a favor do truncamento, **caiu**: 25 dos 52 fósseis de loja eram a regra. A hipótese
     "Parceria concentra fósseis porque gera a resposta mais longa" fica sem a evidência e
     só volta medindo o tamanho da resposta por pilar.
3. **Nenhum gerador lê `stop_reason`** (busca em `src/`, 29/out). Nos geradores de JSON o
   corte vira erro de parse; nas seções em PROSA dos relatórios (capa 400, paradoxo 300,
   contexto 500 tokens) vira **texto cortado no PDF, sem aviso**. Já cobrou antes: o
   classificador subiu 1024→2048 por truncar JSON (`src/classifier/classifier_v3.py:89`).
   **Frente própria**, não entrou na fatia.
4. **A distribuição por perspectiva não é estável.** Mesmo dado, mesmo prompt, duas rodadas:
   total igual (38), mas 5 das 6 perspectivas mudaram (marketing 8→9, ativação 7→9,
   processos 9→8, tecnologia 3→2, produto_preco 2→1). O corte por perspectiva **não vira
   número para o cliente** sem essa ressalva ou uma medição da variação.
5. **O Diagnóstico Pontual e o Resumo Executivo leem sugestões sem filtro de escopo**
   (`src/relatorios/diagnostico_pontual.py:230`, `src/relatorios/resumo_executivo.py:199`:
   só `empresa_id`). Linhas de loja e de agrupamento — órfãs incluídas — entram no impresso
   da empresa; na tabela por pilar do Diagnóstico a ação é `sug[0]`, e o empate de `ordem=0`
   entre empresa e loja é decidido pelo banco. O Plano Executivo não tem o defeito
   (`_rows_resolvidos`). **Medido na 29:** 19 sugestões de loja, em três unidades (410: 4,
   423: 4, 415: 11). **Provado no PDF da 29** (leitura de 29/out, ver §6.31): os dois
   caminhos, dois casos cada. Conserto mergeado na main como `a40a66f` (na branch era
   `5fe3d87`, antes do rebase), no ar confirmado pelo `/healthz` — junto foram mais dois caminhos com o mesmo predicado
   incompleto: o contexto do chat (`src/ia/contexto.py`, listava o D2 duas vezes, a da loja
   como "indisponível — não use") e `_ultima_geracao` da tela.

**Custo do caso:** quatro chamadas pagas e uma hora e meia para achar o que o texto bruto
da primeira falha teria mostrado de graça (registro do Alexandre — ver a trava em §7).

---

### 6.31 Leitura do PDF da 29 (29/out) — o que passou e os defeitos de impresso provados

**A medição do §6.28.5 passou** (Parecer, Resumo Executivo e Diagnóstico Pontual): a capa
diz "Em D2 Eficácia Operacional: 28 críticas para 3 elogios, ratio 0,11"; o Mapa de Lastro
traz "Travado por D2 em 0,11 (28 detratores)" com "Interrompe"; a sequência sai 1º D2,
2º Pa2, 3º A2; nenhum dos três atribui o 0,11 ao pilar.

**Mistura de escopo — os quatro casos do PDF** (§6.30, item 5):
- Diagnóstico, Plano de Ação · Disponibilidade, 2ª linha: "ratio de 9,99 e 60 promotores
  em 74 respostas… 3 detratores" — é a loja 415, D1 ordem 0; a empresa tem 9,00, 72 e 8, e
  a caixa de impacto da mesma linha usa os números da empresa.
- Diagnóstico, Plano de Ação · Parceria, Empatia Comercial: "zero detratores em 170
  respondentes" — loja 423, Pa1 ordem 0; a empresa tem 7.
- Resumo, Produto e Preço, P1: "ratio 2,25 em faixa bom" — loja 415, P1 ordem 1; a tabela
  do mesmo documento diz 1,90, atenção.
- Resumo, Tecnologia, 2ª linha de D1 — loja 415, D1 ordem 2.

**Segundo defeito, que o filtro de escopo NÃO resolve: "Top por perspectiva" é ordem
alfabética do código.** Lido no código (`diagnostico_pontual.py` e `resumo_executivo.py`):
`order_by(subpilar, ordem)` e as 2 primeiras por perspectiva. A1, A2, A3 vêm antes de tudo
— o inverso do Lastro, que põe Aconselhamento por último. No PDF da 29 a seção não tem
nenhuma linha de D2, o gargalo, e são quase todas A1–A3; a página 3 manda atacar D2 e a
página 7 recomenda onze ações sem nenhuma em D2. O título "Top" afirma uma ordenação que
não existe. **Medido depois do filtro de escopo** (consulta só leitura na 29, 29/out,
resultado relatado): o D2 entra em **uma de seis** perspectivas (tecnologia); fica fora de
ativação, marketing, pessoas, processos e produto_preco. Em processos a ação de D2 é a de
ordem 0 e perde para A1 e A2 só pelo alfabeto. **São dois consertos**: o filtro não resolve
este. Proposta em mesa (não decidida): ordenar pela sequência de ação que o próprio
relatório imprime (1º D2, 2º Pa2, 3º A2) — aí "Top" passa a ser verdade. Falta definir o
critério para os subpilares fora da sequência. Fatia própria, depois do filtro de escopo.
**Decidido e construído em §6.32.**

**Backlog de impresso, com prova** (conferido no template/código em 29/out, salvo onde dito):
1. **Legenda N1–N4** (`templates/relatorios/diagnostico_pontual.html:72-93`): a tabela "Os
   5 Níveis de Saúde" lista **quatro** (N2 junta fraco e atenção, "0,5–2,0"), a faixa
   crítica sai "≤ 0,5" e o código usa `<` (FAIXAS_RATIO). Já registrado como frente (§6.28.3);
   o PDF mostra N1–N4 dezenas de vezes nos dois relatórios.
2. **"Reduz 0 detratores e libera 0 conversíveis"** e projeção "9,99 → 9,99": o Plano de
   Ação pega os 3 subpilares de pior ratio do pilar mesmo quando o pilar inteiro é bom e o
   subpilar não tem detrator; a frase de impacto e a projeção saem com zero/sem mudança.
   **Causa medida na 29 (30/out, simulação da §6.32):** o P2 tem 4 manifestações, todas
   elogios, e ganha linha no Plano com impacto zero — o Plano pega os 3 piores de cada
   pilar sem exigir crítica. A correção provável é a mesma régua da §6.32. Fila.
3. **"12 subpilares" escrito à mão no Resumo** (`resumo_executivo.html:124` e `:273`,
   `resumo_executivo.py:430`) — mostra 10; o Diagnóstico diz "10 de 12 com volume".
4. **Layout, relatado da leitura, não conferido:** no Parecer, a linha "caso mai/2026" da
   página dos casos sai por cima do rodapé; o painel de Encerramento Executivo tem cinco
   caixas e quatro dizem "não calibrado" ou traço — e é a última coisa que o cliente vê.

---

### 6.32 Sequência de ação e "Top por perspectiva": uma chave, e o ratio com a base (30/out)

**A regra.** `painel.chave_sequencia` = (grupo, posição do pilar no Lastro, ratio). Grupo 0 =
travando (`abaixo_do_empate`, ratio < `RATIO_EMPATE` = 1,0, comparação estrita) com volume
≥ 30; grupo 1 = travando abaixo de 30; grupo 2 = o resto. Ratio `None` vai para o fim do
pilar. Dois usos, nenhuma cópia: a **Sequência de ação** dos dois impressos (filtro do empate +
corte em 5, `sequencia_de_acao`) e o **Top por perspectiva** (ordena os 12, sem filtro e sem
corte). Antes eram a regra (pilar, ratio) escrita inline duas vezes e o alfabeto do código.

**Por que três grupos e não dois.** A primeira versão (travando, pilar, ratio) fechava o buraco
da chave sem filtro, em que o P1 em 1,90 passava na frente do D2 em 0,11. Mas deixava um
subpilar com 1 manifestação ocupar vaga na frente. Volume baixo **rebaixa, não corta**
("marcar, não cortar", decisão do Alexandre). Quando há mais de 5 travando, o corte leva
primeiro o grupo 1 — os cinco que vão para o cliente são os mais sustentados pela base — e
a linha "Mais N subpilares travados fora da lista: X com base, Y com base pequena" declara
quem ficou de fora (§9). A opção de o grupo 1 sair sempre foi rejeitada: faria o item mais
fraco expandir a lista que o corte existe para segurar.

**O piso de 30 é o do gargalo** (`VOLUME_CONFIANCA_ALTA`, o mesmo de `subpilares_criticos`).
A regra aproxima a sequência da régua do gargalo em vez de afastar. **Não é** o probe da lista
única (gargalo e sequência na mesma régua), que segue separado e não aprovado: a sequência e
a seção concordam entre si, mas nenhuma das duas concorda com o gargalo.

**Sem selo no impresso — o ratio sai com a base.** A ideia era reusar o selo de confiança da
tela (🟡/🔴). Caiu porque nos dois impressos 🔴 já é "N1 · crítico" / "Interrompe", inclusive
no Mapa de Lastro logo acima da sequência: "🔴 4" seria lido como crítico (corolário do §7).
Decisão do Alexandre: nenhum rótulo; mostrar em quanta coisa o número se apoia. A linha sai
"(ratio 0,33 · 3 críticas para 1 elogio, em 4 manifestações)" — "críticas para elogios" é a
forma que a capa já usa (`llm_secoes.py:126`), "manifestações" é a palavra do Parecer; o
total inclui conversíveis. **Os dois termos do ratio vão juntos** (decisão do Alexandre,
30/out): só "críticas em manifestações" engana quando há muito conversível — "10 críticas em
215 manifestações" soa como quase ninguém reclamou, quando só 15 tomaram partido. Na 29 as
duas formas dizem o mesmo (os três travados quase não têm conversível); a diferença aparece
noutra empresa. Singular e plural nos três termos (macro `base`, com teste).
O piso decide a ordem por dentro e **não aparece escrito** para o cliente. A mesma regra foi
aplicada onde o impresso mostrava ratio sem base: a linha 🚩/⚠ do Mapa de Lastro ("28
detratores" → "28 críticas para 3 elogios, em 31 manifestações") e a faixa de 12 subpilares
do Resumo (esta só com o total embaixo do ratio).

**Adiado com motivo — a faixa "Onde investir primeiro" do Resumo fica só com o total.** O mesmo
defeito dos conversíveis vale para ela, e não se mexe agora (decisão de 30/out): (1) é
recapitulação no fim do documento, não onde se decide — quem decide lê a Sequência e o Plano
de Ação, já corrigidos; (2) a 6,5pt, "28/3 · 31" vira notação cifrada, pior que nenhuma;
(3) **o que decide:** a faixa carrega os selos N1/N2/N4, que saem antes da legenda deles — o
próximo item da fila — e ela vai ser redesenhada de qualquer jeito. Mexer agora é arrumar
duas vezes. Entra no redesenho da faixa.

**Defeito pego antes do merge (meu):** na primeira versão a linha ⚠ saía "30 críticas em **0**
manifestações" — o mapa das feridas dos dois relatórios copiava `det` e não `total`, e o
teste da macro passava um dict pronto. Corrigido no mesmo passo dos elogios, com teste de
RENDER dos dois relatórios que falhava antes.

**Título único:** "Sequência de ação — regra de execução" nos dois (eram "Sequência de Lastro"
no Diagnóstico, que já não é Lastro puro, e "Sequência de ação recomendada" no Resumo), com a
regra em palavras na legenda.

**Previsão registrada antes do PDF** (simulação só leitura no Shell do Render, empresa 29,
30/out, resultado relatado; P3 e D3 não têm volume e não entram no `agg`):

```
ordem nova: D2, Pa2, A2, P1, P2, D1, Pa1, Pa3, A3, A1

persp            hoje (alfabeto)   chave corrigida
ativacao         A1#2, A3#2        D2#3, Pa2#5
marketing        A1#3, A2#3        D2#4, Pa2#4
pessoas          A1#1, A2#0        D2#2, Pa2#2
processos        A1#0, A2#1        D2#0, Pa2#1
produto_preco    A2#2, P1#1        Pa2#0, A2#2
tecnologia       D1#1, D2#1        D2#1, Pa2#3

sequência: 1º D2 (0,11 · 28 em 31) | 2º Pa2 (0,22 · 18 em 23) | 3º A2 (0,33 · 3 em 4)

chave antiga (pilar, ratio), mesma tabela:
ativacao       P1#3, P2#2
marketing      P1#0, P2#3
pessoas        P2#1, D2#2
processos      P1#2, P2#0
produto_preco  P1#1, Pa2#0
tecnologia     D2#1, D1#1
```

Linha esperada no PDF: "1º D2 → Eficácia Operacional 🚩 (ratio 0,11 · 28 críticas para 3
elogios, em 31 manifestações) | 2º Pa2 … (ratio 0,22 · 18 críticas para 4 elogios, em 23
manifestações) | 3º A2 … (ratio 0,33 · 3 críticas para 1 elogio, em 4 manifestações)".

Hoje 9 das 12 linhas da seção são de Aconselhamento; com a chave, o D2 aparece em 5 frentes e
o Pa2 nas 6. Com a chave antiga sem grupo, P1 ou P2 abririam **5 das 6** frentes (critério:
primeiro item da frente; só tecnologia abre com D2) — o texto relatado dizia quatro, mas
pessoas abre com P2. O P1 sai da seção — não some do documento: tem ações próprias no Plano
de Ação de Precisão (relatado, não conferido no banco; visto em dois renders de 29/out, com as
linhas "P1 Calibração da Promessa" e "P2 Qualidade da Entrega"). Conferência depois do
deploy: os dois PDFs da 29 contra esta tabela.

**Verificação passou (31/out; deploy `113e234` confirmado no `/healthz` em 30/out 21:51, três
leituras).** Dez de dez contra a previsão, lido nos PDFs da 29 pelo Alexandre e pelo outro
Claude (relatado — eu não li os PDFs): a sequência saiu idêntica nos dois relatórios, com o
singular em "1 elogio"; a seção por frente bateu linha a linha com a tabela (D2 e Pa2 em cinco
frentes, Pa2 e A2 em produto e preço, P1 fora de todas); a linha do Mapa de Lastro traz a
base; nenhuma linha "em 0 manifestações"; título igual nos dois, com a regra embaixo.

**Ficou fora, com motivo:**
- **A tela (Explorar › Planos) não muda nesta fatia.** Ela ordena as estruturais pela
  prioridade derivada do RÓTULO da faixa (`_FAIXA_PRIORIDADE`, `consolidar.py:20` — o padrão
  do §8), sem corte; o Plano Executivo também, via `consolidar_acoes`. Enquanto durar, tela e
  PDF dão **duas respostas diferentes para "o que eu faço primeiro"** no mesmo produto. Frente
  própria.
- **"Em formação" tem dois sentidos na tela:** selo de volume 10–29 no Leaderboard e histórico
  < 3 meses na Governança. Fila.
- **"verbatins" no impresso** (caixa de Engajamento, "alta · 1227 verbatins") é jargão nosso
  num documento que vai para fora: unificar com "manifestações". Fila. Idem o cabeçalho "Det."
  das tabelas de Confronto. **Mesma frente, visto no PDF da 29 depois do deploy:** o documento
  fala três línguas para as mesmas duas coisas — a linha nova diz "28 críticas para 3 elogios,
  em 31 manifestações", a justificativa do modelo logo abaixo diz "28 detratores em 31
  respostas" e a caixa de Engajamento diz "1227 verbatins". Já existia; a correção deixou
  visível. Inclui o texto de modelo (prompt + cache), não só o template.
- O selo de Engajamento já aparece no impresso com 🔴 ("🔴 baixa") — colisão anterior, menor,
  porque leva o rótulo ao lado. Fila.

### 6.33 Legenda dos níveis e horizontes do impresso — o que as sondas de 31/out mediram

Inventário antes da especificação da frente da legenda. Sonda `scripts/sonda_niveis.py`
(só leitura, US$ 0, `55afbea`, saída relatada pelo Alexandre; empresa 4 fora pelo veto).

**Níveis N1–N4 só existem nos templates.** Texto de modelo em cache que cita "N1"–"N5":
**zero** em 405 leituras, 1.734 sugestões e 167 seções de `relatorio_cache`. "nível" aparece
em 50 leituras, 71 sugestões e 17 seções; "faixa" em 82, 247 e 41 — português corrente, fica.
Nada a regenerar por causa da troca. (Se um dia regenerar o `relatorio_cache` que cita
"nível"/"faixa": 11 empresas, US$ 0,57 = R$ 3,30, Sonnet, câmbio 5,80.)

**Onde N1–N4 aparecem no impresso (código):** Diagnóstico Pontual — tabela "Os 5 Níveis de
Saúde" escrita à mão (`diagnostico_pontual.html:72`, diz cinco e lista quatro; "≤ 0,5" está
errado no ponto exato, o código é `< 0,5`), tabela de pilares, Confronto, "O que move de N2 para
N3", quarta tabela; Resumo — pilares, Confronto, faixa "Onde investir primeiro"; Mapa de Lastro
nos dois (cores, sem "N"); Longitudinal — legenda "Mudança de nível", matriz (cor), quebras.
**Duas cópias do mapa faixa→nível:** macro `faixa_to_n` (`_macros.html:29`, lista de rótulos —
§8) e `_NIVEL` (`diagnostico_longitudinal.py:46`).

**O N2 esconde o critério que o próprio impresso usa.** Fraco (0,5–1,0) está abaixo do empate e
trava; atenção (1,0–2,0) não. É exatamente o corte da Sequência de ação (§6.32). O P1 da 29 em
1,90 ficou fora da seção por ser atenção — e na legenda impressa está no mesmo N2 de um
subpilar em 0,8, que entraria. **Escopo da frente:** a linha N2 vira duas, com faixa e efeito no
Lastro de cada uma; o mapa faixa→nível vira fonte única.

**Defeito, entra na frente:** o Longitudinal imprime o nome cru da faixa — "caiu de atencao para
critico", sem acento — na tabela de quebras (`diagnostico_longitudinal.html:140`) e nos Próximos
Passos (`diagnostico_longitudinal.py:273`); o mesmo valor vai ao payload do modelo (`:246`).

**Quebras do Longitudinal com cinco faixas em vez de quatro níveis:** 76 → 79 na base inteira
(+3, todas fraco↔atenção, nas empresas 5, 17 e 25). Pode fazer.

**Item próprio — quebras do Longitudinal em base pequena:** **65 das 79** quebras estão em
célula com menos de 30 manifestações (empresa 5: 12 de 12; 15: 6 de 6; 29: 5 de 5; 17: 18 de
22). A seção reporta em boa parte oscilação de base pequena, como "ruptura de operação". Mesma
família do A2 com 4 manifestações (§6.32). Sem piso hoje. Fila, frente própria.

**Defeito de render — célula de Ocorrências em branco nos Temas.** O número existe ("atendimento
personalizado" = 17, sonda). Reproduzido localmente com PDF real (WeasyPrint): **a linha da
tabela quebra entre páginas** — nome e número ficam no pé de uma página, a continuação do
exemplo desce para a seguinte com as colunas Tema e Ocorrências vazias; nome em duas linhas pode
se partir também. Nenhum template tem `break-inside: avoid` em linha de tabela. **Sintoma
da 29 (descrito pelo outro Claude, que leu o PDF):** no alto da página, cabeçalho repetido,
"atendimento personalizado" e o exemplo presentes, só Ocorrências vazia; "atendimento 18"
completa no pé da página anterior. **Reproduzido com essa aparência exata** (varredura de altura
antes da tabela de promotores, PDF real): o **17 fica sozinho no pé da página de cima**, numa
linha sem nome e sem exemplo — célula de uma linha cabe, nome e exemplo de duas linhas descem.
Mesma causa das duas aparências: a linha se parte. **Consertado** com `tr { break-inside: avoid;
}` em `base_pdf.html` (vale para os cinco impressos que o estendem; o Parecer tem CSS próprio e
só tabelas de layout). Teste `test_pdf_linha_inteira.py` gera PDF e varre a quebra: falha sem a
regra, passa com ela; **pula** onde não há WeasyPrint com libs nativas (a suíte local pula).
Conferência pendente: re-render dos dois relatórios da 29 depois do deploy — nenhuma tabela com
buraco branco grande.

**Temas × base na mesma página.** O impresso conta vínculos tema↔verbatim sem filtro de data; o
motor só vincula a janela dos temas (180 dias antes da última coleta, com texto). Na 29: 74
detratores na base do relatório, 11 dentro da janela, 8 ligados a tema; a tabela soma 6.

**Horizontes — proposta de janela única RETIRADA.** O outro Claude propôs alinhar o diagnóstico
em 180 dias sem ter lido o §4.40.1 e a trava do §7, que já decidiram: horizonte segue o que o
indicador mede; ratio e Índice valem período inteiro. Retirada pelo próprio proponente.
**Mas a segunda metade da trava não é cumprida no impresso:** "a tela declara o horizonte de
cada seção" — o impresso não declara nada, e por isso Temas e o resto se contradizem na mesma
página. **Defeito**; conserto = uma linha por seção com o período; entra na frente da legenda
(mesmos templates).
- A prova de agosto cobriu só o Índice PDPA (+0,2 a +2,1). **Gargalo e Sequência medidos em
  31/out** (`scripts/sonda_horizonte.py`, `13492f5`, saída colada pelo Alexandre; empresa 4 fora).

**Medido (sonda_horizonte, 31/out).** Base: 41.269 verbatins, 42% dentro dos 180 dias; 9.139
detratores, 48% dentro. **`retencao-aplicar` nunca rodou** (nenhuma linha em
`eventos_manutencao`) — nenhum verbatim foi podado até hoje.

```
empresa                   gargalo inteiro -> 180d   1º seq inteiro -> 180d   subs < 30 na janela
5  Grupo Carbel           D -> D                    P2 -> D1                 8 de 11
6  Hermes Pardini         P -> P                    P1 -> P1                 3 de 12
7  AmBev Service Desk     D(D1) -> D(D1)            D1 -> D1                 4 de 8
15 Club Med (teste)       P -> P                    P2 -> P2                 9 de 11
16 Club Med Brasil        P(P1) -> Pa(Pa2)          P1 -> Pa2                7 de 12
17 Localiza               P(P1) -> P(P1)            P1 -> P1                 3 de 12
18 Empresa Pesquisa (t.)  A -> A                    D2 -> D2                 5 de 5
20 Teste Dener I (t.)     — -> —                    D1 -> D1                 5 de 5
25 Lab. Marcelo Magalhães P -> —                    P1 -> P1                 8 de 10
27 Grupo BEXP             P -> P                    Pa2 -> P1                8 de 9
29 Unimed Circuito        D(D2) -> —                D2 -> P1                 9 de 10
gargalo muda em 3 de 11; 1º da Sequência muda em 4 de 11
```
(Das 11, três são teste — 15, 18, 20. Nas 8 reais o gargalo muda nas mesmas 3.)

**Dois motivos diferentes, e é o que importa:**
- **Club Med Brasil — muda de verdade.** P1 no período inteiro, Pa2 nos últimos 180 dias, com
  volume de sobra (14.596 verbatins, 4.783 na janela, 7 de 12 subpilares abaixo de 30). O
  gargalo estrutural está sendo puxado por dez anos de base.
- **Unimed (29) e Lab. Marcelo (25) — o gargalo some.** ⚠️ Leitura do código, não do relato:
  `gargalo_detalhe` devolve `None` quando **nenhum pilar está quebrado** — a soma do pilar não tem
  piso; só o subpilar crítico exige 30. Na 29, a janela tem 435 manifestações, nenhum pilar fica
  abaixo do empate pela soma, e o D2 não elege porque tem menos de 30. "—" é "nada quebrado na
  janela", que mistura "melhorou" com "base pequena por subpilar". Não é "sem volume" — a
  empresa tem volume; os subpilares não.
- Fora do gargalo: em Carbel e BEXP o gargalo é o mesmo e o **1º da Sequência muda** (P2 → D1;
  Pa2 → P1).

**Conclusão (aprovada pelo Alexandre):** a decisão do §4.40.1 de usar o período inteiro se
confirma, agora com prova — no volume atual, 180 dias não diagnostica a maioria das contas. Mas
a Club Med Brasil mostra que o diagnóstico estrutural pode estar desatualizado sem ninguém ver.

**Especificação recebida (31/out), vai junto com a frente da legenda.** Uma linha nova, calculada
e impressa, junto do gargalo no Mapa de Lastro dos dois impressos (lugar do "Travado por"),
comparando o gargalo do período inteiro com o dos últimos 180 dias. Sempre escrita — silêncio
não se distingue de "não calculado" (§9). Travas: **uma régua** (`gargalo_detalhe` com
`agregar_subpilares(desde=...)`, mesmo piso, nenhuma regra nova); **uma definição de "últimos
180 dias"** (`temas.janela.data_corte`, âncora na última coleta, não hoje); **fora do modelo**
(não entra em prompt nem narrativa; custo zero).

**Correção registrada (31/out, do outro Claude, que a escreveu):** a leitura "na Unimed o gargalo
some por ausência de diagnóstico por falta de volume" não se sustenta — a 29 tem 435
manifestações na janela e nenhum pilar travado. Retirada por ele.

**Decisões (31/out, aprovadas):**
1. **Gargalo some na janela:** fato com os números, sem interpretação — "Nos últimos 180 dias
   nenhum pilar trava (435 manifestações; 9 de 10 subpilares com menos de 30)". Os dois números
   saem do mesmo `agregar_subpilares`; nenhuma régua nova. Redação final no PDF.
2. **Sem gargalo nos dois períodos:** imprime (§9) — "Sem gargalo no período inteiro nem nos
   últimos 180 dias".
3. **"O mesmo gargalo" = pilar E subpilar eleitor.** "P(P1) → P(P2)" é achado e sai.
4. **O 1º da Sequência entra na MESMA linha:** a linha compara o gargalo; quando o 1º da
   Sequência também muda, acrescenta uma oração; quando só o 1º muda, a linha fala só dele.

**Previsão por empresa (da sonda; conferir o PDF contra ela):**
```
5  Carbel        gargalo igual (D)            · 1º da Sequência muda: P2 → D1
6  Pardini       igual (P), 1º igual (P1)
7  AmBev         igual (D/D1), 1º igual (D1)
15 Club Med (t.) igual (P), 1º igual (P2)
16 Club Med BR   gargalo muda: P1 → Pa2       · 1º da Sequência muda: P1 → Pa2
17 Localiza      igual (P/P1), 1º igual (P1)
18 (teste)       igual (A), 1º igual (D2)
20 (teste)       sem gargalo nos dois períodos, 1º igual (D1)
25 Lab. Marcelo  nenhum pilar trava em 180d (8 de 10 subpilares < 30), 1º igual (P1)
27 BEXP          gargalo igual (P)            · 1º da Sequência muda: Pa2 → P1
29 Unimed        nenhum pilar trava em 180d (435 manif.; 9 de 10 < 30) · 1º muda: D2 → P1
```
- **Achado no caminho, não medido:** a linha "180 dias — Parecer" do §4.40.1 parece desatualizada
  (não há 180 no `parecer.py`; a conduta vem da janela da coleta RA + maturidade de 30 dias). Ler a
  função inteira antes de corrigir a tabela.

**Item próprio — o Longitudinal ancora os trimestres em HOJE, não no dado.** `montar_dados` pega
`_ultimos_quarters(6)`, que parte de `datetime.utcnow()`
(`diagnostico_longitudinal.py:_ultimos_quarters`). Contra a regra do §7 ("ancorar em `MAX(data)`
e não em hoje, senão uma pausa de coleta esvazia a janela e o indicador some") — a mesma que a
Previsibilidade, a Trajetória e a Concentração já seguem. Consequência: **conta parada vai
mostrando trimestres vazios à medida que o tempo passa, sem nada ter mudado**, e as quebras
somem com eles; o documento lê ausência de coleta nossa como ausência de dado (§9). Não é da
frente da legenda; mesma família da semana. Fila, frente própria; antes de corrigir, medir
quantas empresas têm hoje trimestre vazio só por causa da âncora.

**Poda de verbatim.** Nenhuma rotina automática apaga, arquiva ou ignora verbatim antigo. A base
de cada empresa cresce sem limite. A única poda é `flask retencao-aplicar` (`app.py:242`):
manual, **sem cron**, DELETE de tudo com mais de 18 meses (`PDPA_RETENCAO_MESES`) **em todas as
empresas de uma vez**, irreversível. Se já rodou em produção: a `sonda_horizonte` lista as
execuções em `eventos_manutencao`. Apagar o antigo continua fora de cogitação (§4.41: custa
regeneração de temas, e o Longitudinal vive do histórico); se o diagnóstico precisar de janela,
o caminho é filtrar no cálculo.

---

## 7. Decisões de método travadas (não reabrir sem Alexandre)

- **`server_default`: `sa.text(...)` para EXPRESSÃO, string crua para LITERAL — e
  modelo × migration se conferem lado a lado.**
  ⚠️ **EMENDADA em 04/set.** A primeira redação — *"é `sa.text(...)`, NUNCA string
  crua"* — **induzia ao erro na metade dos casos**:

  | O default é… | Forma certa | O que a forma errada faz |
  |---|---|---|
  | **expressão SQL** (`true`, `false`, `now()`) | `server_default=text("true")` | a string crua vira o literal `'true'` **typeof=text**, e `.is_(True)` casa **zero** linhas |
  | **literal de string** (`'empresa'`, `'padrao'`) | `server_default="empresa"` | `text("empresa")` viraria **identificador sem aspas** |

  O SQLAlchemy **cita** a string crua → `DEFAULT 'empresa'`; `text()` passa o SQL
  **cru**. São idiomas opostos para necessidades opostas — e a trava escrita só para
  metade dos casos é pior que nenhuma, porque tem forma de regra fechada.
  **Medido nos dois sentidos:** string crua em booleano → `typeof=text`, zero linhas
  (§6.23.1); string crua em literal → DDL correto, `default="'empresa'"` conferido no
  `PRAGMA` (fatia 1 da §6.22). **Precedentes:** `SondaIAExecucao.valida` (expressão)
  × `Fonte.ra_modo` e `Empresa.sonda_grao` (literais).
  ⚠️ **A divergência é silenciosa por construção:** a suíte exercita o schema do
  MODELO, prod recebe o da MIGRATION — **o teste passa nos dois enquanto mentem**.
  **Toda migration que declara `server_default`, `nullable`, CHECK ou UNIQUE abre o
  modelo ao lado antes do commit.** O conserto estrutural (um teste que monta os
  dois schemas e aponta a divergência) é a §6.23.

- **A SUÍTE NÃO EXERCITA MIGRATION — verde não significa que o `alembic upgrade
  head` roda.** A suíte monta o schema do **modelo** (`Base.metadata.create_all`); o
  alembic só roda no `preDeployCommand`, em prod. **Uma migration quebrada passa por
  toda a suíte e falha no deploy.**
  🔒 **Regra: frente com migração exige executar `upgrade` E `downgrade`
  explicitamente antes do merge** — em banco descartável, conferindo o **DDL
  resultante** (`PRAGMA` / `information_schema`), não só o "rodou sem erro".
  ⚠️ **O incidente que a comprou (04/set, fatia 1 da §6.22):**
  `op.create_check_constraint` solto levanta `NotImplementedError: No support for
  ALTER of constraints in SQLite dialect`. Em prod (Postgres) passaria — e **todo
  `alembic upgrade head` em dev morreria**. A suíte estava **verde**. Pego por
  execução, corrigido com `op.batch_alter_table` (padrão da casa: `b8c9d0e1f2a3`,
  `c3d4e5f6a7b8`).
  É o outro lado da §6.23: lá modelo e migration **divergem**; aqui a migration
  **nem roda**, e nada na suíte percebe. Nos dois, a §1 é o que salva —
  **demonstrar, não inspecionar.**

- **INVALIDAR MEDIÇÃO SÓ POR DEFEITO DO INSTRUMENTO** (03/set). *Invalida-se por
  defeito do **INSTRUMENTO** — termo, prompt, vendor, janela — **nunca por
  desgostar do RESULTADO**. O motivo é obrigatório e fica gravado.*
  ⚠️ **A razão é o que dá força à trava:** sem critério escrito, invalidar vira
  **botão de apagar resultado inconveniente** — e **um instrumento que apaga o que
  não gosta deixa de ser instrumento**. É a honestidade-de-estado (§9) aplicada à
  própria medição: o mesmo rigor que exigimos do dado, exigido do nosso julgamento
  sobre o dado.
  **Forma:** `SondaIAExecucao.valida` (boolean) + `invalidada_motivo` obrigatório,
  **não** um valor novo em `status`. `status` é o CICLO DE VIDA da máquina;
  `valida` é JULGAMENTO sobre o INSUMO — "um campo, dois significados" é o §7
  cobrado caro. Marcar `'falhou'` resolveria a leitura pelo mecanismo certo e
  **escreveria estado falso com consumidor visível**: a aba diria *"as IAs não
  retornaram"*, quando retornaram.
  **A execução invalidada NÃO é apagada** — sai da leitura, fica no banco. A
  evidência do que a IA respondeu é achado (estados 3 e 4 acima), não lixo.
  ⚠️ **E o motivo declara a PROCEDÊNCIA do que afirma.** No caso da BEXP o termo
  perguntado foi **inferido do código** (`_nome_empresa` = `empresa.nome`), não lido
  de campo — porque a coluna que grava o termo ainda não existe (§6.22.7). O motivo
  registra isso **como inferência**. É a §3: *eliminação não é verificação*.

- **AUSÊNCIA DE REPUTAÇÃO EM IA É LEITURA, NÃO FALHA DE COLETA** (03/set). Mesma
  lógica que o método já usa para o silêncio: **distância zero não é ausência de
  sinal**. Invisibilidade não é dado faltando — é **o estado da marca no lugar para
  onde a decisão do consumidor está migrando**, e isso se declara.
  **Cinco estados, todos declaráveis — nenhum é "sem dado":**
  1. **Reconhecida e correta** — a IA descreve o que a empresa é.
  2. **Reconhecida e DISTORCIDA** — a IA fala bem de quem o cliente reclama.
     Caso: Localiza, IA positiva contra 1.047 detratores.
  3. **INVISÍVEL** — a IA não sabe quem é. Não é buraco de medição: é resultado.
  4. ⚠️ **INVENTADA** — a IA afirma o que é falso. Caso: o Gemini diz que a BEXP
     representa **BMW e MINI**; ela vende **Porsche, Jeep e Audi**. **É pior que
     invisibilidade — é dano ativo, e é mensurável** (afirmação verificável contra
     o cadastro).
  5. ⚠️ **VISÍVEL NA LOJA, INVISÍVEL NO GRUPO** — o quinto, que a BEXP expôs e que
     nenhum framework prevê: a reputação **existe**, mas está toda depositada nas
     **bandeiras dos fabricantes**, não na razão social do grupo. É achado de
     método, não defeito de instrumento.
     ✅ **MEDIDO em 03/set**, não inferido: *"Porsche Center São Paulo Oeste"* é
     reconhecido pelos **três** modelos com detalhe correto, enquanto *"Grupo BEXP"*
     e *"BEXP Jeep"* voltam vazios ou inventados (§6.22.4).
  🔒 **Consequência que trava desenho:** o Ato 2 · Vitrine **NÃO bloqueia por
  ausência de reconhecimento — bloqueia por ausência de SONDAGEM.** São coisas
  diferentes. **Sondagem rodada com resultado "não reconhecem" é CONTEÚDO, e
  conteúdo forte.** Confundir os dois transforma um achado em buraco.

- **Escala/valência = sempre 1 a 5** (5★ prom · 4-3★ conv · 2-1★ detr). Pergunta
  mista/nota nasce com 1-5.
- **Gargalo = 1º pilar CRÍTICO na ordem P→D→Pa→A** (crítico precede posição),
  não min-ratio. Ferida ≠ gargalo; não tirar método do peso de uma fonte.
- **Identidade: funde por chave única (email/id_cliente), NUNCA por nome.**
  Nome = rótulo de exibição; "primeiro nome vence" (import não sobrescreve nome
  existente). Pessoa por chave sem nome → entra em IDENTIFICADAS como "(sem nome)",
  clicável (falta rótulo, não identidade); "anônimo" = quem não tem Pessoa, não
  clicável. Normalização idêntica entre canais → cross-fonte colapsa.
- **Trava de reenvio: link=reenvio (SUBSTITUI); Excel=trajetória (MANTÉM todas).**
  Cada onda = pesquisa nova.
- **Import não cria local desconhecido** (guard backend pula a linha + avisa;
  dropdown fechado é UX). Locais cadastrados ANTES do import.
- **A pesquisa é uma FONTE, não o produto** — o produto é o diagnóstico.
- **1 caso RA = 1 verbatim** (a queixa; réplicas/respostas NUNCA viram verbatim).
- **PII no Parecer: mascarar IDENTIFICADOR estruturado de terceiro (CPF/placa/
  protocolo/email/telefone), NÃO nome.**
- **Diagnóstico geral = all-time; cruzamentos com voz recente = janela 180d.**
- **Parecer: precisão factual > retórica; gate de maturidade** (conduta só
  julgada com ≥50% dos casos >30 dias); **falha de síntese nunca vira PDF mudo**.
- **Vitrine: corte é de mercado, herdado por setor, NUNCA por empresa.**
- **Voz de IA fora da base do cliente. Grão NULL = voz da marca.**
- **ORIGEM: cadeia Essência→Significado→Direção→Caminho→Resultado**; ruptura no
  elo vazio mais a montante; herança leva impacto (forma degradada nomeada).
- **Visão por recorte: Painel/Diagnóstico INTOCADOS** (sustentam o Parecer). A
  visão fina (pessoa/pesquisa) é tela nova/aba isolada, componentes compartilhados.
- **Frente que mexe em tela = preview real antes do merge** (na prática, teste de
  dono do Alexandre, pois o Code não acessa prod).
- **Selo de pendência: um estado, um selo por FONTE** — a pendência (verbatim com
  texto sem embedding) é da fonte, não do lugar onde é renderizada; o selo aparece
  em toda ocorrência da fonte (partial compartilhado). Regra por-fonte agrupa por
  `Verbatim.fonte_id` (pega import solto que o por-pesquisa perde).
- **Nota no modelo de import = dropdown de lista INLINE `"1,2,3,4,5"`** (validação
  padrão, não x14) — pra renderizar no Numbers. Referência a aba (list x14, ex.
  Unidade) fica invisível no Numbers; lista fixa curta vai inline.
- **Validação da pergunta = duas camadas separadas na origem:** 🔴 DETERMINÍSTICO
  (`_checar_deterministico`, sempre `bloqueia`, roda fresco, é o PORTÃO de
  aprovação) vs 🟡 LLM ADVISORY (`juiz.py`, sempre `avisa`, nunca bloqueia,
  CACHEADO por hash de conteúdo). O juiz nunca trava aprovação; só o determinístico
  trava. Não fundir as duas camadas.
- **Cache do advisory:** `validacao_json` = `{hash, advisory}`; hash =
  `enunciado+formato+subpilar_alvo+opcoes_json`. Recomputa só a pergunta cujo hash
  mudou. A escala (`_com_escala_padrao`) é injetada ANTES de semear o hash. Juiz
  roda com `temperature=0` e sob `try/except` (falha → só 🔴 + flag, nunca 500).
- **Auto-save de campo na tela de pesquisa = htmx nativo, NUNCA JS interpolado
  em atributo.** O subpilar salva no `change` via `hx-post`+`hx-include="closest
  form"` (posta o form inteiro, não perde o enunciado). Regra dura por causa das 3
  quebras `on*`/`|tojson` da sessão: nada de `onchange="...{{ }}..."`. Enunciado
  segue com "Salvar texto" explícito (não auto-save, pra não criar corrida
  save↔Revalidar).
- **Criação de pesquisa em branco = caminho ADITIVO** (`criar_pesquisa_vazia`),
  não toca a geração LLM (`criar_rascunho`/`gerar_pesquisa` intactos). `ordem`
  fora do hash → `deletar_pergunta` re-sequencia sem invalidar o cache do juiz.
- **Guard de aprovação: exige ≥1 pergunta DE CONTEÚDO** — âncora de unidade
  (`gerada_por_ancora`) não conta. Impede publicar survey vazio (buraco que a
  porta em branco abre).
- **Visão Financeira: "deixado na mesa" = distância entre cenários, NUNCA perda
  causal.** A tela projeta os 3 cenários que os números do cliente desenham (banda
  ±20% fixa, horizonte 12m); a régua relacional posiciona entre eles. Termo→R$:
  recompõe Σprom/Σdet e recalcula UM ratio (nunca soma ratios). Retenção/Expansão
  saem duros dos inputs; **Aquisição é estimativa ancorada no sinal da Vitrine**
  (rótulo `≈`, mais suave — só o "deixado na mesa" dela, não os cenários). Despesa
  de aquisição (CAC×volume) é presente/DRE → CONSTANTE, à parte, não varia com a
  banda. Trava de autoria: todo R$ com "com base nos números que você informou".
- **Snapshot financeiro = foto imutável do instante** (foto_json copia VALORES,
  não ponteiros de período) — recompute da régua não toca foto salva. Mesma
  disciplina do verbatim imutável. Dado financeiro do cliente = primeira vez que o
  PDPA guarda isso; expurga via cascade (`zerar_cliente`), pede jurista p/ evoluir
  a cliente-vê.
- **A Visão Financeira fala LÍNGUA DE CEO, não língua de método.** Número cru
  (ratio) nunca em destaque → barra+cor+rótulo em palavra; sem "exposição
  relacional"/"régua"/"ratio-CX" na tela visível. Copy de tela que o cliente vê é
  travada por ANEXO VISUAL aprovado (não descrição em prosa no brief) — foi o que
  impediu o Code de reescrever em economês. Cores seguem a identidade do sistema,
  não o hex do mock.
- **Aquisição = par de duas lentes** (relação-existente ratio-CX ≠ reputação de
  entrada Vitrine) — nunca fundir num número só; "+Vitrine" num número que só usa
  ratio-CX é rótulo falso. Divergência entre lentes vira leitura, não bug.
- **Drill "por que" da Visão Financeira EXPLICA, nunca PROMETE.** Descreve a
  mecânica (qual pilar move o termo, qual elo travado) + linka pro Diagnóstico/
  Planos; NUNCA "faça X e recupere R$ Y". O bastão passa pro Diagnóstico sem levar
  o R$ junto. Mesma armadilha do "não prometer número", agora no 2º nível.
- **A chave de identidade tem ESCOPO: e-mail é GLOBAL, id_cliente é POR EMPRESA.**
  `PessoaIdentificador.empresa_id` (NULL=global / preenchido=por-empresa) + dois
  índices parciais, no lugar da UNIQUE global. `id_cliente=X` na empresa A e na B são
  **pessoas DIFERENTES** — o id só é único dentro do CRM que o emitiu. A **Pessoa
  segue global** (mesmo e-mail = mesma pessoa cross-empresa); muda só o escopo da
  chave CRM. Não confundir com a trava de fusão do §3 (funde por chave única, nunca
  por nome) — aquela diz POR QUE funde; esta diz ONDE a chave vale.
- **Corolário de exibição (cross-tenant):** **id_cliente fora de contexto de empresa
  = DEFEITO** (o mesmo número existe em duas empresas, exibi-lo solto mente).
  **E-mail é global como CHAVE, mas o VALOR exibido/usado é POR TENANT** — e-mail que
  só a empresa A coletou não aparece na B (vira a nota "reimporte"). Merge global não
  autoriza exibição cross-tenant; a distinção é de LGPD, não de conveniência.
- **Régua só vale no contexto em que foi calibrada.** Quatro instâncias do
  mesmo erro apareceram em 02-03/ago: (1) min-ratio sobrevivendo à regra
  sequencial de gargalo; (2) manchete lendo PILAR onde a história é SUBPILAR;
  (3) corte de estrelas (4,5★) aplicado à escala 0-10 do RA — reprovando uma
  empresa RA1000; (4) faixa do Índice Geral desalinhada da régua de ratio.
  Antes de aplicar um corte, faixa ou seleção a uma fonte ou nível novo,
  verificar se a escala é comensurável. **Quando não houver régua calibrada, o
  instrumento não emite veredito** — exibe informativo, na mesma disciplina do
  "não medido nunca vira zero" (cap. 15). Ausência de régua ≠ reprovação.
- **Coleta de RA é SEMPRE capada e fatiada — NUNCA janela ampla em run único.**
  Run acima de ~8 min morre por OOM (exit 137, 256 MB) e entrega **zero**; só
  runs curtas e capadas (≤500 itens, <90s) completam. `ra_max_casos` NULL = 0 =
  ilimitado é armadilha: pede tudo e perde tudo. Para janela passada, a única
  via é fatiar em blocos rasos com `dateFrom`/`dateTo` estreitos. Não estimar
  alcance por tempo nem por janela de meses — o que decide é o CAP.
- **Regra de gargalo: um único caller canônico.** Toda superfície que marca ou
  exibe gargalo usa `gargalo_sequencial`; `min(ratio)` local é proibido. Quando
  o gargalo é None, a tela DIZ que não há elo travado (estado vazio explícito) —
  nunca fica muda nem mantém subtítulo mandando "resolva o gargalo".
- **Total de casos RA em entregável impresso vem SEMPRE com a janela.** O total
  sem período mente por omissão quando a coleta é amostra (Localiza: 672 casos
  em 17 dias, contra ~1.200/mês reais). Datas derivadas do dado
  (`Caso.criado_em_origem`), nunca hardcoded.
- **Texto de LLM em cache sobrevive a mudança de regra.** Mudou regra canônica →
  varrer o que está cacheado e afirmar a regra antiga (manchetes, leituras
  editoriais, sínteses). O skip-por-hash preserva o fóssil silenciosamente.
  Mordeu duas vezes em 02/ago: leitura diagnóstica de P1 e capa do Resumo
  Executivo.
- **Display pode ser neutralizado sem desligar o veredito.** Quando uma régua é
  reconhecidamente inválida para uma fonte mas o veredito a jusante ainda tem
  valor, separar as duas camadas (`estilo_neutro` no `_sinal`) é preferível a
  remover a fonte do motor. A inconsistência assumida deve ser **datada em
  comentário no call-site e travada por teste** que prove a convivência
  deliberada de `status` ativo com display neutro.
- **⚠️ CUSTO DE PROBE PAGO — DECLARAR EM REAIS, ANTES DO BLOCO, SEPARADO DA
  RECOMENDAÇÃO.** Em 05/ago, probes do Apify sugeridos sem o custo em destaque
  consumiram **US$ 277 (~R$ 1.600)** — incluindo uma cobrança de US$ 125
  DUPLICADA porque um heredoc pareceu travado e foi mandado rodar de novo (ele
  estava executando). O crédito zerou e bloqueou a validação do cron.
  Regra: nenhum bloco que toque serviço pago vai junto de "vale a pena rodar";
  o valor em reais vem primeiro, em destaque, e a aprovação é explícita e
  separada. Probe pago não é sugestão — é pedido de autorização de gasto.
- **Coleta de RA: a ABERTURA é imutável, a CONVERSA evolui — são coisas
  diferentes e se coletam de formas diferentes.** O diagnóstico nasce da
  abertura (§7: 1 caso = 1 verbatim, a queixa). Coletar só a abertura elimina
  re-visita, coorte, ledger, roteamento por porte e OOM de uma vez. O modo
  COMPLETO (+ conversa) é opt-in e hoje está DECIDIDO NÃO FAZER.
- **O gargalo da coleta de RA era o PAYLOAD, nunca o volume.** 5.000 aberturas
  em 60s a 256MB. Não estimar alcance por tempo, memória ou janela de meses —
  o que decide é o CAP e se a thread vem junto.
- **Cap 0 = NÃO COLETAR** (era "ilimitado", a armadilha que causou julho).
  Piso 30 (abaixo disso os subpilares não cruzam os limiares de Proximity e
  clustering; temas viram artefato de K-means). Default 250. Cap ≥ inflow ×
  intervalo, senão aberturas se perdem no LATEST-N.
- **Toda coleta paga registra `ColetaExecucao`.** Coletor que engole erro e
  script que sai com código 0 fazem o Render marcar falha como sucesso —
  foi assim que 17 runs pagas falharam em julho sem ninguém saber. Instrumentar
  vem ANTES de exibir: painel sobre dado incompleto é teatro.
- **Régua de canal isolado precisa declarar escopo, RAZÃO e ponte.** A aba RA
  mostra Pa2 onde o Diagnóstico mostra Pa1 — divergência real e informativa
  (quem reclama formalmente já tentou resolver). Sem a RAZÃO no rótulo, o
  operador acha que um dos dois está errado.
- **Fórmula, faixa e régua têm que conversar — e a fórmula é a que costuma
  estar errada.** Padrão que se repetiu três vezes: as FAIXAS e a RÉGUA DE
  RATIO vêm do Manual e estão certas; a FÓRMULA foi inventada num hotfix
  (`99011d4`, 24/05) copiando o v2, com fatores de escala (`×2` no Índice,
  `/2` na Previsibilidade) que **não estão no Manual**. O resultado é sempre o
  mesmo tipo de defeito: uma escala Manual-fiel aplicada a números que outra
  escala não-Manual produziu. Antes de recalibrar uma faixa, **verificar se a
  fórmula é a do Manual** — recalibrar faixa para compensar fórmula errada
  esconde o problema em vez de resolver.
- **Ausência de base nunca é resultado bom.** Eixo sem dado não vira "1", nota
  sem medição não vira default alto, cap sem valor não vira ilimitado. Cada uma
  dessas produziu um número que mentia para cima: Previsibilidade 100 para
  empresa vazia, 95,6 para empresa de uma loja, coleta ilimitada que morria por
  OOM. Quando não há base, o valor é **None** e a tela diz que não mediu.
- **Mudança de fórmula em valor PERSISTIDO exige recompute explícito.** O
  `skip_unchanged` compara o hash dos DADOS, e a fórmula não entra nele —
  fórmula nova sobre dados iguais é pulada, e o valor velho fica no banco
  indefinidamente. O pipeline normal, o watchdog e o botão "reprocessar" não
  corrigem. Toda frente que mude cálculo persistido tem duas partes: o merge e
  o recompute. E o revert também: `git revert` volta o código, não os valores.
- **Documentação user-facing versionada faz parte de toda frente de fórmula.**
  Existem DOIS manuais: o `.docx` canônico (não trackeado) e o
  `docs/DESCRITIVO_EXPLORAR.md` (versionado, servido em `/manual`). Três frentes
  seguidas corrigiram código e `.docx` e esqueceram o `.md` — o produto ficou
  ensinando fórmulas que não existiam mais. A seção de consistência de cada
  frente lista explicitamente o `.md` versionado.
- **Nunca calibrar régua contra base congelada.** Quando a coleta está parada,
  o dado serve para saber que a série EXISTE, não para definir corte, janela ou
  densidade. E indicador que depende de frescor deve dizer **indisponível** —
  nunca "estável", nunca "em queda". Instrumento que lê ausência de coleta como
  deterioração culpa o cliente pela nossa lacuna.
- **Dado sem dimensão não entra em conta.** `sem_lastro` fica fora de todo
  denominador — ratio, Índice PDPA, Teto, Previsibilidade, Concentração,
  trajetória. Aparece só na contagem bruta e na linha "Fora dos 4 pilares",
  que existe para declarar o que ficou de fora.
- **Evidência fraca se DECLARA, não se descarta nem se pondera.** Review só-nota
  é a forma mais comum de manifestação hoje — descartá-lo jogaria fora sinal
  real. Ponderá-lo exigiria decidir quanto vale, sem base para calibrar. A saída
  é exibir a proporção e o volume de relatos, deixando a leitura se ajustar.
- **Horizonte de leitura segue o que o indicador MEDE, não um padrão único.**
  Posição estrutural (Índice PDPA, ratios) vale all-time; consistência
  (Previsibilidade) vale 12 meses; assunto vivo (temas) vale 6; baseline de
  anomalia não se janela. Alinhar tudo num número atropela decisões que já têm
  razão. **E a tela declara o horizonte de cada seção** — misturar janelas sem
  declarar é pior que ter uma só.
- **Descarte de série é sempre determinístico e ancorado no DADO.** Ordenar
  antes de cortar (senão a métrica oscila entre execuções sobre o mesmo dado), e
  ancorar em `MAX(data)` e não em "hoje" (senão uma pausa de coleta esvazia a
  janela e o indicador some).
- **Custo em regime, não na base de teste.** A base atual é pequena e está
  congelada — medir custo nela subestima por ordens de grandeza. Os ratios
  mensais pareciam irrisórios (200-500 linhas) e em produção seriam 1,68M por
  coleta diária. Antes de descartar uma otimização por "custo baixo", calcular
  o cenário de cliente real com cadência real.
- **Trabalho pesado só roda com material novo — e o gate lê ESTADO, não
  evento.** Contar o que está pendente (e não o que acabou de chegar) faz o
  volume acumular entre coletas, protegendo empresa parada sem congelar empresa
  pequena.
- **Premissa de custo também se reavalia.** "Exige migração de schema" arquivou
  a janela de Concentração/Gini — e era falso: o cálculo lia o Verbatim direto,
  e a correção era um filtro numa query. Antes de arquivar uma frente por custo,
  confirmar o custo. E quando o dono insistir que algo vai doer no futuro,
  reavaliar em vez de repetir a premissa antiga.
- **`except` que colapsa causas distintas cega o sistema.** Falha de infra e
  descarte legítimo retornando o mesmo valor tornam impossível qualquer guard —
  não há o que contar. Antes de construir heurística de detecção, verificar se
  as causas são distinguíveis na origem.
- **Não corromper a semântica de um modelo para acomodar um caso.** Tornar
  `fonte_id` nullable acomodaria a falha de pós-coleta ao custo de o modelo
  deixar de significar "coleta de uma fonte", para sempre. Quando dois eventos
  têm naturezas diferentes, mantê-los em modelos separados e mesclar na LEITURA
  preserva a distinção que unificar apagaria.
- **"Código morto" REGISTRADO não é código morto VERIFICADO.** O
  `PENDENCIAS_TECNICAS.md` listava `_check_acesso` como dead-code a remover — e
  ele é o único gate de autorização por-empresa em duas rotas. Deletar sob o
  selo "higiene" abriria um buraco de segurança. **Toda remoção de código morto
  exige confirmação de que nenhum caminho o chama**, e quando a nota estiver
  errada, corrigir a NOTA importa tanto quanto o código: ela é o que induz o
  próximo a errar.
- **Comando pago em lote precisa de retry, commit incremental e teto que aborta
  DURANTE.** O `--max-usd` que só estima antes não protege; o que aborta no meio
  sim. E sem retry em 429/5xx, um engasgo transitório da API derruba um run de
  milhares de chamadas.
- **Não monitorar comando em lote de perto.** Commit em degraus produz platôs
  que parecem travamento — e interromper por causa disso destrói o lote em voo.
  Deixar rodar até o resumo final.
- **O LASTRO É DO PILAR — decidido com comparativo (21/ago), não reabrir sem
  refazer o teste.** Avaliado trocar o estado do pilar da SOMA dos prom/det dos
  subpilares para o PIOR SUBPILAR (a soma faz o subpilar mais falado decidir:
  Pa1 com 2.506 paga o buraco de Pa2 com 1.047). Rodado em 9 empresas: a proposta
  **colapsa o gargalo em "P" em 7 de 9** — porque as faixas `<0,5` e `0,5–1,0`
  foram calibradas contra ratio de PILAR AGREGADO e, aplicadas a subpilar,
  reprovam quase tudo (Localiza pior/pilar = 0,14/0,21/0,01/0,56). **Piso de
  volume não corrige** — os subpilares que puxam nas empresas reais têm volume
  alto (P1 108, Pa2 73, Pa2 181); o piso só mata os casos de brinquedo. E na
  Localiza, o caso que motivou a discussão, **a proposta não muda nada** (P
  precede Pa na sequência). **O sinal que a soma mascara é tratado por DECLARAÇÃO
  DE ESTADO** (divergência pior × gargalo), não por mudança de régua. Caso
  registrado de sub-aviso: **BH Airport**, soma diz gargalo None com 125
  detratores em P1 (207 manifestações). Faixas próprias de nível-subpilar só com
  base de clientes para calibrar — mesma disciplina do Índice PDPA sem faixa.
- **"ALTO" tem TRÊS SENTIDOS — nunca filtrar por ele.** Em `consolidar_acoes` a
  prioridade vem da fonte: Diagnóstico/Estrutural = faixa do subpilar; N5 =
  impacto qualitativo do LLM; Anomalia = severidade. Filtro por
  `prioridade=="alto"` mistura os três e engole subpilar saudável (Pa1 9,99 num
  cenário de "pontos de maior prioridade"). Seleção de cenário é por **FAIXA**.
- **`dados_hash` NULL é STALE, e o hash só nasce com o texto.** Ausência de base
  nunca é resultado bom (mesma família de Previsibilidade 100 em empresa vazia e
  cap 0 = ilimitado). **SEM backfill de hash**: carimbar o hash de hoje num texto
  de ontem certifica o fóssil como fresco — transforma defeito visível em defeito
  permanente e invisível. Única saída de `sem_hash` é regenerar (pago).
- **Inventariar consumidor pela leitura direta do campo NÃO BASTA.** O dado viaja
  por funções intermediárias que o apagam da busca: o inventário de
  `LeituraDiagnostico.leitura` achou 6 consumidores; `.acao` chega ao cliente
  também via `consolidar_acoes`, revelando mais 3 (Plano Executivo, Parecer/Ato 4,
  contexto do LLM) — dois deles impressos. Varrer o campo E os agregadores.
- **Régua que nasce no call-site precisa SUBIR PARA FUNÇÃO.** O guard de staleness
  existia inline num único lugar (aba Diagnóstico) e todos os outros consumidores
  eram cegos. O padrão se repete: quem sente a dor primeiro implementa local, e a
  ausência vira invisível. Toda régua com mais de um consumidor é função canônica
  com um caller por consumidor (molde de `gargalo_sequencial`).
- **ELIMINAÇÃO NÃO É VERIFICAÇÃO.** Em 21/ago, "o hash tem de divergir, logo
  `dados_hash` é NULL" foi aceito como conclusão — era suposição sobre o conteúdo
  do payload, nunca checada. Custou duas fatias. O sinal contrário estava na
  tabela e passou batido (a empresa que multiplicou a base por 30 apareceu com
  ZERO divergências, e a base parada com 12 de 12). **Quando o hash é suspeito,
  comparar TEXTO × DADO direto, sem o hash na conta** — foi o scan que fechou em
  um turno. E: **não comparar o numerador de um subpilar com o denominador da
  empresa** (foi assim que "18 detratores" de A2, base 31, virou "fóssil" contra
  os 6.523 da empresa).
- **Impresso que vai ao cliente BLOQUEIA, não degrada.** Ressalva de rodapé num
  PDF é pior que não gerar: o cliente lê o número e a ressalva vira letra miúda.
  O lugar de parar é antes do arquivo existir, com a mensagem nomeando o que
  regenera (molde do gate de maturidade §4.28). E o gate levanta **antes do passo
  pago** — gate barato antes de gasto.
- **Consumidor que ESCREVE é prioridade sobre os que exibem.** Contexto de LLM
  alimentado com texto velho produz texto novo com o número morto dentro, agora
  sem hash que o denuncie: exibe-se o fóssil num caso, replica-se num artefato
  limpo no outro.
- **Prompt que equilibra N universos não aceita o N+1 sem vocabulário próprio.**
  O prompt do Parecer já separava concentração-RA × intensidade-todas-fontes com
  guards pesados; somar ferida × elo travado deu quatro sinais relacionados e o
  LLM colou nos dois primeiros previews, além de reaproveitar "onde dói" (que era
  dos universos) para a ferida. Cada distinção nova precisa da SUA palavra, e as
  antigas precisam ser reservadas explicitamente.
- **RÉGUA COMPARA NÚMERO, NUNCA RÓTULO.** `faixa in ("critico","fraco")` é lista de
  rótulos, não condição: equivale a `ratio < 1,0` hoje e mente **em silêncio** se
  uma faixa for renomeada — nada quebra, o flag só some. Eram 5 cópias do padrão,
  todas agora delegando a `abaixo_do_empate(ratio)` sobre `RATIO_EMPATE`. Rótulo é
  **tradução** da régua, jamais a régua. (Exceção legítima e declarada: gate de
  notabilidade, que de fato seleciona por faixa e não por limiar.)
- **COPY COMPARA A FAIXA, NUNCA O LIMIAR** — o dual da trava acima. A célula que
  diz "concentrada/espalhada" compara `faixa_concentracao(...)`, e não reescreve
  `>60%` / `<30%` no template nem em comentário. Copy que reencoda limiar mente em
  silêncio quando o limiar mudar. Mesma família do prompt que reencoda regra.
- **FRENTE QUE TOCA EXIBIÇÃO VARRE TELA E IMPRESSO NO MESMO PASSO.** Três vezes na
  mesma sessão a tela recebeu a correção e o PDF ficou de fora: o callout da
  ferida interna (Fatia 7), o decimal, e o acento nas faixas. São superfícies
  diferentes do mesmo dado — e **o impresso é o que vai ao cliente**.
- **UMA PÁGINA USA UM CRITÉRIO ÚNICO DE NOMEAÇÃO.** A aba Perguntas nomeava "o
  subpilar em questão" pela **ferida** (max detrator) em duas células e pelo
  **`pior`** (menor ratio) em outras duas — e qual aparecia dependia de a empresa
  ter jornada configurada. Se dois critérios coexistem numa superfície, a diferença
  precisa ser **explícita na copy**; caso contrário, um dos dois sai.
  ⚠️ Corolário: **a comparação só é honesta contra a propriedade que ELEGEU o
  objeto.** A ferida é eleita por volume de detrator, então a sonda é comparada
  contra isso — não contra valência dominante nem contra ratio, que reproduziriam
  a contradição num subpilar com muito promotor E muito detrator.
- **A régua tem GRÃOS; inventário é por grão, não por superfície.** A régua do
  pilar estava unificada há fatias, e mesmo assim o defeito reapareceu três vezes —
  porque a **marcação de subpilar** e o **texto editorial** nunca foram extraídos.
  Unificar uma camada não unifica o conceito.
- **VOLUME ABSOLUTO E TAXA SÃO COISAS DIFERENTES, e a copy diz qual está falando.**
  A ferida (max detrator absoluto) pode ter ratio saudável: BH Airport, Qualidade
  da Entrega com 495 detratores e ratio 1,71. A célula que pergunta "o que não
  funciona" declara: *"o volume dói, a taxa não."*
- **DEFEITOS PEQUENOS EMPILHADOS PARECEM FALHA DE SISTEMA.** O cadastro da empresa
  25 (§4.59) não coletava por **cinco** causas independentes, nenhuma grande:
  importador gravando `ativo=False` em silêncio, botão de coleta aparecendo em
  local sem fonte ativa, dois toggles parecidos aninhados, `status` sem
  `server_default`, e o resolvedor de Place ID morto em prod por nome de variável.
  Consumiram uma tarde. **Ao diagnosticar "não funciona", não pare no primeiro
  achado** — conte quantas causas há antes de concluir.
- **O LOG DE ACESSO É O PRIMEIRO LUGAR, NÃO O ÚLTIMO.** Na sessão de 26/ago,
  quatro investigações read-only de código e três hipóteses de causa (persistência
  quebrada, assimetria de sentido no toggle, htmx morto por CDN) — todas erradas.
  A resposta estava no log desde o primeiro minuto: os PATCH eram todos de
  `/ui/locais/`, nunca de `/ui/fontes/`. **Quando o sintoma é "o botão não faz
  nada", o log de acesso responde antes de qualquer leitura de código.**
- **ESTADO QUE O HUMANO AFIRMA TAMBÉM SE VERIFICA.** "Inativei e ativei todas as
  17 fontes" foi registrado como fato e sustentou duas hipóteses erradas. Eram
  dois cliques num toggle (que voltam ao ponto de partida) e, depois, cliques no
  controle errado. **Antes de concluir a partir de uma ação relatada, perguntar o
  que exatamente foi clicado, quantas vezes e onde.**
- **DEPLOY MATA A DAEMON-THREAD — NÃO EMPURRAR COM RUN EM ANDAMENTO.** A coleta
  on-demand e o pós-coleta/classificação rodam em **daemon-thread do worker web**
  (`_rodar_async`, `src/coletor/orquestrador.py:223`). Todo push para `main` dispara
  o auto-deploy do Render (On Commit), o worker é reciclado e a thread morre no meio
  — **inclusive push doc-only**, que rebuilda a imagem igual e ainda roda o
  `preDeployCommand` (alembic + o gate de calibração, 1 chamada Haiku real).
  O estrago é retomável, não silencioso: o serial commita a cada `chunk` (200) e o
  batch persiste o `batch_id` (`_reatar_batches_abertos` retoma na próxima rodada —
  o lote segue rodando na Anthropic mesmo com o worker morto); a `ColetaExecucao`
  fica presa em `rodando` até o reaper de 1h, e o cron `pdpa-watchdog` (6h) recolhe
  o pós-coleta parcial. **Regra: com run em andamento, o push espera.** Se não puder
  esperar, confirmar antes que não há execução viva. Watchdog é rede, não licença.
- **CUSTO REGISTRADO CONSTANTE É ARTEFATO, NÃO MEDIÇÃO.** Um valor idêntico em
  milhares de chamadas com entrada e saída variáveis nunca é medido — e é **pior
  que campo nulo, porque parece medido**. Nulo faz desconfiar; número faz usar.
  Caso (27/ago): 3.513 linhas de `classifier_metrics` com exatamente `$0,0000175`,
  que é o test-double `input_tokens=10, output_tokens=5`
  (`tests/test_batch_classificar.py:22`) com o desconto de batch. **A suíte escreve
  telemetria no banco de dev** — cada `pytest` acrescenta linhas —, então estimativa
  de custo tirada dessa tabela nasce contaminada. Foi o que aconteceu: o defeito
  atribuído ao leitor de `usage` do batch (`pos_coleta.py:559`) não existe; o código
  lê certo.
  ⚠️ **O defeito real é o outro lado: em PROD a tabela está VAZIA.**
  `_registrar_metrica` só escreve em SQLite (`_get_db_path`, `classifier_v3.py:331`
  devolve `None` fora de `sqlite:///`), e prod é Postgres. Consequência que importa:
  `_obter_gasto_mensal_sonnet()` (`classifier_v3.py:347`) soma dessa tabela e devolve
  sempre `0.0`, então o teto mensal de Sonnet (`CLASSIFIER_MONTHLY_BUDGET_USD`,
  default US$ 50) **nunca dispara em produção** — o `sem_orcamento` de
  `pos_coleta.py:544` é constante `False`. Guard verde na suíte, morto em prod.
  Mesma família do `custo_apify_centavos` NULL (§4.59.3).
- **CHECKBOX SEM `name` FAZ O FORMULÁRIO PARECER SALVO.** Um `<input
  type="checkbox">` sem atributo `name` **nunca é submetido** — o navegador não o
  inclui no POST. Se um JS traduz o clique para outro campo, o controle vira
  *proxy*: o que o operador vê e o que o banco recebe são coisas diferentes, e o
  formulário responde 200 nas duas. **Nada no linter, no teste ou no template
  acusa** — é a mesma família do toggle aninhado do §4.59 (dois controles
  parecidos, um não resolve o outro) e do `dados_hash` NULL: **a tela exibe um
  estado que o banco não tem.**
  Caso (§4.60): "coletar automaticamente" (`fonte_item_edit.html:31-32`) escreve
  `ra_coortes_ativas` por `recalcRA` (`detalhe.html:289`); com 0 gravado, o
  `ra_padrao_off` desliga a coleta de aberturas e **o botão nem renderiza**.
  ⚠️ **O agravante, e é o que generaliza:** o checkbox **lê de um OU de dois
  campos e escreve em um só.** `ra_padrao_off = coortes <= 0 OR cap <= 0`
  (`ui/__init__.py:165`) decide o `checked`; o clique escreve só `coortes`. Com
  `cap=0` e `coortes=1` o box aparece desmarcado embora o campo que ele controla
  esteja ligado — marcá-lo não acende nada, e desmarcá-lo (confirmando o que a
  tela já dizia) **desliga o segundo eixo de verdade**. É o §7 "uma fonte de
  verdade por conceito" na superfície de entrada: **controle que lê de uma régua
  composta e escreve numa parte dela mente nas duas direções.**
  **Regra:** todo controle de formulário ou tem `name` e persiste sozinho, ou
  declara no template **qual campo ele dirige** — e o teste exercita **o controle
  que o humano toca**, não o campo que o handler lê. Critério da contagem: os 21
  `def test` de `tests/test_ra_config.py` são POSTs do test-client Flask, que
  monta o corpo com os campos passados à mão — **nenhum executa o JS**, logo
  nenhum poderia ter pego isto. **A suíte fala a língua do campo; o operador fala
  a língua do checkbox.** Cobrir de verdade exige teste de RENDER (o `checked` que
  o template emite) ou de browser, não mais um POST.
- **QUANDO A FATIA DEIXA UM DEFEITO DE FORA, ESCREVA O TESTE QUE TRAVA A
  NÃO-CORREÇÃO.** Escopo declarado em prosa (no report, no commit, no comentário)
  **não é executável** — a fatia seguinte não o lê, e a correção "óbvia" entra de
  carona meses depois sem ninguém notar que era outra frente, com outro alcance e
  outro gate. O teste que afirma *"aqui continua quebrado, de propósito"* é a única
  forma de escopo que **falha quando alguém extrapola**.
  Caso de origem (03/set, §4.60): a 1ª versão da fatia de tela fazia o botão do
  local **sumir** quando todas as fontes estavam inativas — metade do §6.15 pela
  porta dos fundos, num commit que dizia não tocar nele. O ramo `{% else %}` foi
  restaurado com o botão velho intacto e travado por
  `test_local_com_fontes_todas_inativas_mantem_o_botao_velho`.
  **Regra:** toda fatia que declara "não conserta X" ganha um teste que **prende o
  comportamento defeituoso de X**, nomeando no docstring a frente que vai consertá-lo.
  O teste morre junto com o defeito — é a frente dona que o remove, e ter de removê-lo
  é o sinal de que ela chegou no lugar certo.
  ⚠️ Vale só para defeito **deixado de fora por decisão**, com frente registrada.
  Não é licença para congelar defeito por inércia: sem frente dona no §6, o teste
  vira cimento.


- **PREVIEW QUE RODA NO SHELL SÓ USA SÍMBOLO QUE JÁ EXISTE EM PROD.** Se a
  validação depende de código da própria branch, ela é **pós-merge por natureza** —
  e o honesto é **dizer isso na proposta**, em vez de prometer preview e descobrir
  no `ImportError`.
  ⚠️ **Três vezes em um dia (04/set)**, sempre pelo mesmo gesto: escrevi o bloco
  olhando o código **que eu acabara de escrever**, não o que está **rodando**. O
  símbolo estava na minha frente; que ele não existisse em prod não aparece em lugar
  nenhum enquanto se escreve.

  | Fatia | O que o bloco importava | Existia em prod? |
  |---|---|---|
  | §6.22 fatia 3 · preview de prosa | `classificar_estado` | não |
  | Card da Vitrine · preview | o `parecer.html` novo | não |
  | Fonte dominante · preview de facts | `leituras_independentes`, `_ferida_por_fonte` | não |

  🔒 **A checagem é MECÂNICA, não lembrança:** antes de entregar bloco de preview,
  `git show <SHA-de-prod>:<arquivo> | grep <símbolo>` para **cada** símbolo
  importado. É o mesmo gesto da §3 do CLAUDE.md — referência que entra em documento
  é aberta antes de entrar.
  ⚠️ **E o dano não é o bloco que não roda.** A promessa de preview **entrou na
  decisão de aprovar** as três fatias: foi uma garantia oferecida no momento exato
  em que Alexandre decidia, e que eu não podia dar. O critério que separa os dois
  casos:
  - **Preview possível ANTES do merge** — o bloco só chama o que já está em prod
    (probe da ferida, probe de contagem dos pareceres cacheados).
  - **Validação PÓS-MERGE por natureza** — qualquer coisa que exercite função nova,
    template alterado ou coluna nova. Aqui a proposta declara *"não há preview
    prévio; a conferência é depois do deploy, e estes são os gates"* — e nomeia os
    gates, que é o que dá ao humano o mesmo poder de veto, só que depois.

- **QUANDO A CAMADA DE DADO FORMATA, A DE EXIBIÇÃO NÃO FORMATA — e vice-versa.
  UMA fonte por decimal.** A camada de dado devolve **número ou `None`**; o template
  formata com `| virg`. Placeholder de ausência (`"—"`) é decisão de **exibição**:
  assá-lo no dado é o que faz o travessão duplicar quando a frase já tem o seu.
  ⚠️ **O incidente (04/set, `945e438`):** `parecer.py` devolvia `"0,06"` (string já
  com vírgula, via `f"{x:.2f}".replace(".", ",")`) e a fatia anterior aplicou
  `| virg` por cima. `virg` faz `float(x)` → `ValueError` → **`"—"`**. O ratio da
  ferida virou travessão em **duas superfícies do impresso** (card "A voz pública" e
  Ato 2 · Intensidade), e saiu **`"o ratio é — — 35 detratores"`** — o placeholder
  mais o traço literal da frase.
  ⚠️ **E a suíte inteira passou (1964 verdes).** O motivo é a parte que interessa:
  **asserção de TEXTO aceita placeholder.** `"—"` é string válida, renderiza, não
  levanta nada. 🔒 **Regra: campo numérico se trava pelo TIPO**
  (`assert not isinstance(v, str)`), não pelo texto renderizado — porque a saída
  errada deste defeito **é** texto bem-formado.
  ⚠️ **Havia uma terceira, já armada e invisível:** `ato2a.nota_media` também saía
  com `else "—"` e o template também aplicava `| virg(1)`. Não aparecia porque
  `virg("—")` devolve `"—"` **por acaso** (cai no mesmo `except`). Trocar o literal
  de fallback bastaria para expor. **Varredura completa de `parecer.py` fechou em
  três campos; nenhum outro módulo mistura as duas camadas** (`app.py:112`,
  `impacto_rs.py:188`, `painel_governanca.py:107` e `painel.py:128` formatam **dentro
  de frase interpolada**, e nenhum recebe filtro).

- **TEXTO DECLARADO PELO CLIENTE É LITERAL — LLM NÃO O REESCREVE, NEM "COMPRIMIDO".**
  Missão, visão e valores são o que a empresa **declara**; o Parecer os imprime crus
  do cadastro. Se o texto estiver ruim, **edita-se o cadastro** — não se parafraseia
  na saída.
  ⚠️ **O caso que comprou a regra (04/set, empresa 27):** `parecer.html` preferia
  `d.sintese.essencia` — o prompt mandava, com todas as letras, *"cada campo
  REESCRITO em 1-2 linhas"* — sob o rótulo **"A essência declarada"**. Medido em prod,
  os três campos divergiam do cadastro, e a visão **trocou o juiz declarado**:

  | | texto |
  |---|---|
  | **cadastro** | "de acordo com os nossos indicadores e das montadoras" |
  | **impresso** | "reconhecido por clientes e montadoras" |

  A empresa declara ser medida pelos **próprios indicadores e pelas montadoras**; o
  impresso a fez prometer **reconhecimento pelo cliente** — num Parecer cujo Ato 3
  acusa exatamente falha com o cliente. **Atribuiu-se à empresa uma promessa que ela
  não fez, na direção que o próprio relatório contradiz.**
  ⚠️ **Dois agravantes de mecanismo:**
  1. **O texto mudava entre gerações sem ninguém editar o cadastro** — cada
     re-síntese produz paráfrase nova. Nenhum diff, nenhum log, nenhum hash: o
     `dados_hash` cobre os **fatos de entrada**, não a prosa de saída.
  2. **O Ato 1 é o confronto declarado × o que as IAs respondem.** Com o declarado
     parafraseado, **o confronto compara duas paráfrases** — o instrumento mede a si
     mesmo.
  🔒 **Corolário:** o lado **declarado** de qualquer confronto é inatacável por
  construção. Todo campo que o cliente escreveu entra no impresso **byte a byte**, e
  a saída do LLM nunca pode vencê-lo — nem por preferência de template, nem por
  cache antigo. **O teste trava os dois lados:** que o literal aparece, e que a
  paráfrase de um cache velho **não** aparece.

- **EXEMPLO DE PEDIDO A LLM NÃO SAI DA PEÇA QUE ESTÁ SENDO MEDIDA.** Exemplo é
  instrução: o modelo o reproduz quando a peça casa com ele. Se o exemplo nasceu do
  comentário sobre a peça de teste, a próxima leitura dessa peça **mede o exemplo, não a
  regra**, e o acerto tem forma de prova.
  ⚠️ **O caso que comprou (13/10, Avaliador):** o exemplo de "falta não nega o que a
  peça tem" (nome e e-mail → canal, horário, prazo) veio da Office Total; a leitura
  seguinte da Office Total saiu com esse item quase literal. 🔒 **Regra:** exemplo de
  pedido é **inventado** e conferido contra a peça de teste (a palavra-chave não pode
  aparecer nela). E a mesma peça não calibra indefinidamente: depois de algumas
  leituras ela é a régua, não o teste (§4 do `CLAUDE.md`).

- **RESULTADO PAGO NÃO SE DESCARTA POR FALHA DE UMA ETAPA POSTERIOR.** Quando um
  processo em etapas paga cada etapa, a falha da etapa N **não** apaga o que as etapas
  anteriores já entregaram: o resultado parcial é gravado e a falha é **declarada** no
  que faltou.
  ⚠️ **O caso (13/10, leitura 4 do Avaliador):** os quatro pilares estavam lidos e
  pagos; o resumo estourou o orçamento da leitura e o motor levantou a exceção da
  leitura inteira. R$ 1,26 sem nenhum item na tela. Hoje a análise fica pronta com os
  itens e "Resumo não gerado (motivo)". É a §9 do `CLAUDE.md`: degradar de forma
  auditável, nunca jogar fora.

- **REVERTER CÓDIGO QUE TROUXE MIGRATION NOVA MANTÉM O ARQUIVO DA MIGRATION.** O
  `alembic upgrade head` do código antigo não conhece a revisão gravada no banco e
  falha. **Medido em 13/10** (Postgres local): `Can't locate revision identified by
  'a8c9d0e1f2b3'`, banco intacto. Que o deploy então aborta com a versão anterior no ar
  é ⚠️ **dedução, NÃO medida** (`set -e` no pre-deploy + comportamento do Render; nunca
  testado no Render). O commit
  de reversão tira o código e **deixa o arquivo da migration**; o upgrade vira no-op e o
  app sobe. Desfazer a migration (downgrade) apaga registro em prod, e isso é vetado.

- **PEÇA DE GABARITO É LIDA POR PESSOA ANTES DE A FERRAMENTA RODAR NELA, UMA VEZ SÓ.**
  Depois que alguém vê o resultado da ferramenta sobre uma peça, aquela peça **não volta
  a ser gabarito nunca mais**, para ninguém que viu. Ler depois e concordar é
  concordância, não medição: o resultado já ancorou a leitura.
  ⚠️ **Aconteceu duas vezes na frente do Avaliador:** os oito documentos de 11/10 (o
  "gabarito" foi gerado por leitores-modelo e descrito como lido à mão) e a Office
  Total (o Alexandre e o Dener viram a leitura do modelo em 12/10 antes de ler).
  🔒 **Regra:** a peça de gabarito é escolhida, lida por pessoa e registrada **antes**
  de a ferramenta tocá-la; o registro diz quem leu, quando, e que nenhum resultado
  existia. Peça já vista por alguém fica fora, inclusive "só para conferir".
- **MUDANÇA NO PEDIDO A LLM SÓ VALE DEPOIS DE MEDIDA POR LEITURA PAGA.** Regra escrita no
  pedido é intenção; o modelo a segue ou não. Sem uma leitura paga que mostre o efeito, a
  regra é hipótese, e regra que não segurou e **fica** no pedido é pior que nenhuma:
  daqui a três meses alguém acha que o problema está resolvido.
  ⚠️ **O caso (14/10, Avaliador):** "número da seção só na citação" piorou de 7 para 11
  itens em 28. 🔒 **Regra:** toda mudança no
  pedido sobe a versão e é medida por leitura paga antes do merge; a que não segurou sai
  do pedido no mesmo passo e, quando der, vira código. Na terceira falha da mesma regra,
  não há quarta redação: muda a pergunta.

- **UMA LEITURA POR PEÇA.** A peça não é relida para comparar saídas e escolher a melhor.
  Leituras da mesma peça podem divergir **no mérito**, não só na seleção (§4.64: a mesma
  garantia lida como "transfere o risco" e como "inverte o ônus"). Escolher entre leituras
  é escolher o veredito. 🔒 **Regra (operação de 29/10 em diante):** se a leitura sai
  ruim, o defeito é da ferramenta e se conserta na ferramenta, não na escolha do que
  entregar.

- **VARREDURA LOCAL EXCLUI ARQUIVO DE CLIENTE VETADO ANTES DE ABRIR.** Contar, medir ou
  extrair "só localmente" ainda é abrir o arquivo. ⚠️ **O caso (14/10):** um PDF e um
  Word da Tech Mahindra ("TM x HRST" passou pelo filtro "tech|mahindra|ambev") foram
  abertos em varreduras de calibração. 🔒 **Regra:** a lista de exclusão (Tech Mahindra,
  Ambev, "TM x" e o que mais for vetado) é aplicada à lista de arquivos **antes** de
  qualquer leitura, e a lista final é conferida a olho quando o acervo é pessoal.

- **NÚMERO PREVISTO EM ESPECIFICAÇÃO SE MEDE ANTES DE CONSTRUIR.** Tabela de resultado que
  descreve o que o conserto "vai dar" tem a forma de conferência e não é. ⚠️ **O caso
  (15/10, ligadura):** a especificação dizia que a medida de palavra partida poria o
  Keynote no pypdf e manteria o PowerPoint no pdftotext; rodada, fazia o contrário nos dois.
  Na rodada seguinte, a minha previsão para o Pages (7) estava errada (5). 🔒 **Regra:** a
  medida roda primeiro como medição, fora do código; se o número não bate com o previsto,
  para e reporta antes de escrever código. Vale para previsão de quem escreve a
  especificação e de quem implementa.

- **MUDANÇA NO PEDIDO SE MEDE NO ALVO E FORA DELE, COM O CRITÉRIO DE DESFAZER ESCRITO ANTES.**
  Instrução nova no pedido não fica onde foi colocada. ⚠️ **O caso (16/10, §4.66):** a
  exceção do forte tirou a contradição do P2 em duas de três leituras e, junto, tirou o forte
  do D2, do Pa3 e do A3; os fortes caíram de 10, 8 e 7 para 4, 3 e 3. Só se viu porque o
  critério (abaixo de 6 fortes, desfaz) foi escrito antes de rodar e contava os doze
  subpilares, não só o alvo. E a saída tinha sido tirada em 15/10 com base em uma leitura.
  🔒 **Regra:** toda mudança no pedido se mede em mais de uma leitura, conferindo o alvo
  **e** o que estava certo antes; o critério de desfazer é escrito antes da primeira leitura;
  decisão de pedido não se toma com uma leitura só. Defeito de julgamento que resiste a três
  tentativas no pedido sai do pedido (conferência humana ou segunda passada).
  ⚠️ **De novo (17/10, §4.67):** zero Sim e achado repetindo veredito não se moveram com
  definição nova nem com etapa movida e proibição escrita. Terceira vez na semana. 🔒 Quando a
  forma do pedido já foi trocada e o defeito ficou, a base de comparação é leitura humana, não
  uma quarta redação.

- **IDENTIFICADOR COPIADO DE SAÍDA SEM RÓTULO TEM A FORMA DE FATO E NÃO É.** ⚠️ **O caso
  (19 a 21/10, §4.68):** a consulta de 17/10 imprimia dois hashes de doze caracteres lado a lado,
  sem nome de coluna. O Claude copiou o do texto extraído como se fosse o `conteudo_hash`, e o
  critério do teste ("o mesmo hash de 17/10") ficou dois dias escrito com o valor errado. Só
  apareceu porque o script conferia a constante contra o banco e parou antes de gastar.
  🔒 **Regra:** consulta cuja saída vai virar referência imprime o nome de cada valor
  (`hash_html=`, `hash_texto=`); valor copiado de saída é conferido pelo nome do campo antes de
  virar constante (CLAUDE.md §3).

- **NO WORD DO PARECER, O MESMO TRECHO NÃO APARECE EM DOIS SUBPILARES — MESMO QUE UMA MARCA FIQUE
  SEM CITAÇÃO.** Decisão de 22/10 (`02cb6b5`): trecho já impresso num subpilar não volta noutro,
  a não ser que o subpilar fique vazio sem ele ou que a pessoa o escolha ("usar este no
  parecer"). O trecho repetido fazia o parecer parecer enchido. Desde 23/10 conta como repetido
  também o par com a maior parte em comum (`d390cc8`), e o subpilar completa até quatro trechos
  com o segundo trecho das marcas que têm mais (`dd8ca8a`); o teto de quatro fica.
  **O custo, medido em 23/10** (script só de leitura sobre a tela corrigida e a mesma seleção
  do Word, nas três peças lidas até então): **#31** (Localiza) 5 de 29 marcas respondidas sem
  citação, 3 pelo teto de quatro e **2 pelo trecho já impresso noutro bloco**; **#32**
  (E2Carbon) 0 de 17; **#33** (Fibrav) 0 de 16. **Duas marcas em 62, as duas numa peça só.**
  A marca sem citação continua com o nome na linha da página da frente: quem lê sabe que a peça
  diz aquilo, só não vê a citação naquele bloco. Observado nas três: o buraco aparece em peça
  rica, onde um trecho serve várias marcas, e some em peça magra.
  🔒 **Regra:** não reabrir sem um número novo. Se a conta passar de umas poucas marcas por
  peça (com "dez" a conta muda, palavra do Alexandre), roda-se o mesmo script nas peças da
  época e o assunto volta com o número. O script fica fora do repositório
  (`~/Documents/PDPA-pareceres/sem_citacao.py`; shell do Render, `python sem_citacao.py 31 32
  33`), porque lê leitura de peça de cliente.

- **QUANDO O IMPRESSO CONTRADIZ O DIAGNÓSTICO, A PRIMEIRA PERGUNTA É SE O PROMPT RECEBEU O
  DADO — NÃO SE O MODELO ERROU.** Registrada em 29/out (§6.28.2): o Parecer disse "sem
  gargalo identificado" para empresa com subpilar a 0,02 e 300 de volume, porque a ferida
  interna nunca entrou nos fatos do prompt. Não era alucinação: era ausência de entrada.
  É a §15 do CLAUDE.md na forma mais pura.
  🔒 **Regra:** antes de mexer no texto do prompt ou culpar o modelo, liste os fatos que o
  prompt recebe e confira se o dado da contradição está entre eles.

- **TODO GERADOR LLM GUARDA O TEXTO BRUTO DA RESPOSTA QUE FALHOU.** Regra do Alexandre,
  29/out (§6.30): o Pa2 da 29 custou quatro chamadas pagas e uma hora e meia para descobrir
  um corte que o texto bruto da primeira falha mostrava de graça. Guardar o bruto é o
  conserto que paga os outros.
  🔒 **Regra:** gerador novo (ou mexido) loga — ou persiste — o texto bruto, o motivo de
  parada (`stop_reason`) e o uso de tokens de toda chamada que não virou resultado, com a
  empresa, o escopo e o alvo. Falha sem bruto não é falha registrada.

- **TESTE DE LINHA IMPRESSA GERA O RELATÓRIO — NÃO MONTA O DADO NA MÃO.** Registrada em 30/out
  (§6.32): a linha ⚠ do Mapa de Lastro saiu "30 críticas em 0 manifestações" na branch, com o
  teste da macro verde — ele passava um dict pronto, com `total`, e o caminho real (o mapa das
  feridas dos dois relatórios) não copiava o `total`. Só apareceu porque o relatório foi
  renderizado. Pego antes do merge; teria ido para documento de cliente. Mesma família da
  §5 do CLAUDE.md: o dado viaja por montagens intermediárias que o teste da ponta pula.
  🔒 **Regra:** linha que vai para o impresso tem teste que gera o relatório pela rota (dado
  no banco → montagem → template) e confere o texto. Teste de macro com dado montado à mão
  pode existir ao lado, para o plural e o formato, mas não substitui o de render.

---

## 8. Estado dos SHAs (todos Live · atual `c84f867`, conferido no `/healthz` em 29/11)

**Avaliador de documentos (só admin):** `7fe0662` (régua + dados) → `37e81aa`
(extração + conferência de citação) → `ee248c5` (tabela) → `9cb4bc0` (motor) →
`cfee054` (serviço, gate, retenção) → `fbe69e5` (tela) → `d3413dc` (direção 1) →
`61fc694` → `01c70f3` (preview) → `507a778` (por pilar) → `b74e662` → `3835eaa`
→ `a8a04fc` (por pilar padrão). §4.63. **14-15/out** (Live, cada etapa conferida no
`/healthz` em 15/10): `d0bd1cb` (PDF ilegível) → `76e5c50` → `4486a5f` → `1ee8880` → `e5e3d16`
→ `b67bd2a` → `f09f701` (página pública) → `9ffcc8b` → `b73e2ad` (Word) → `2e2aba1`
(PDF por dois extratores) → `a760865` → `d3eb28e` → `2fb4974` (forte, maiúsculas,
tabela). §4.64. **15/out:** `0f58a84` (docs) → `0aae9ee` (ligadura, Live 13:39) →
`b90875f` (403 × senha, Live 20:21) → `0517adb` (coerência do forte) → `63c3f69` (docs,
Live 21:00). §4.65. → `6c58d42` (horário de Brasília, Live 21:50). **16/out:** `05daf9b`
(coerência nos dois pedidos, Live 21:04) → `2b01beb` (exceção do forte, Live 21:45) →
`f6b1634` → `f9cadd5` (apagar leitura, Live 22:14) → `bb6121b` (revert do `2b01beb`, Live
22:17). §4.66. **17/out:** `3b744bb` (docs, Live 15:30) → `08f4154` (saída nova, fatia 1, Live
16:32) → `0955295` (fatia 2, Live 16:43) → `e2bf48f` → `16e6823` → `ceee011` (a virada para o
veredito, Live 17:27) → `37bbb3d` → `5e1815c` → `c38357c` → `145d7a9` (v21 e rodapé, Live 18:53)
→ `3f146f7` (fatia 4, limpeza; Live). §4.67. **17 a 21/out:** `0b844ab` (v23,
temperatura 0) → `c9a624d` (v24, data nos achados) → `521e65d` (Manual v11) → `9553322` (marcas,
fatia 1) → `d6a9c7c` (fatia 2) → `03a0d59` (motor, fatia 3a) → `2e27cae` (virada, v25, Live 19/10)
→ `d886386` (Manual v12) → `cc9430e` (conferidor, v26; a mergear). §4.68.

**Import/identidade/recorte:** `f86aa54` (modelo grão) → `eb4689a` (link interno)
→ `779bbfc` (identidade unificada) → `a4f0dc0` (modelo por empresa + rótulo) →
`2827626` (guard backend) → `b964e05` (trava reenvio) → `f3c7517` (total+selo) →
`3a1004e` (exclusão coleta-blind) → `231f23b` (motor regua_recorte) → `5b59b7b`
(tela de pessoa) → `265a1a6` (motor regua_pesquisas) → `c18a023` (aba Pesquisas) →
`3988548` (funil coerente) → `7a0d04f` (polimento) → `7aa22eb` (seeder ident.).

**Fluxo "espelhar pesquisa do cliente":** `701a8a1` (fix excluir) → `2c5f714`
(subpilar inválido) → `c564e60` (escala no nascimento) → `f895b7a` (modelo
Respostas: nome + dropdown unidade + trava 1-5).

**Import dropdown + selo por fonte:** `5128d64` (nota vira dropdown lista inline
1-5 no modelo Respostas + selo "⏳ aguardando processamento" por FONTE no detalhe
da empresa; suíte 1580 verde). Live 16/jul 23:19.

**Reforma tela de pesquisa · Onda 1 (17/jul):** `fd949fb` (juiz LLM cacheado por
conteúdo + `temperature=0` + try/except; `_com_escala_padrao` compartilhado matou
divergência B3; seções 🔴/🟡 + botões nomeados em `_cards.html`; `validacao_json`
repurposado morto→cache `{hash, advisory}`). Suíte 1586 verde. Live
(`5128d64..fd949fb`).

**Reforma tela de pesquisa · Onda 2 (17/jul):** `6c48af7` (subpilar auto-save via
htmx nativo + "✓ aplicado" efêmero via `tocada_id`; `criar_pesquisa_vazia` +
`pesquisa_criar_vazia` + botão "Começar em branco" sem LLM; `deletar_pergunta`
re-sequencia 1..N; guard de aprovação âncora-só). Suíte 1595 verde. Live
(`fd949fb..6c48af7`). **Reforma da tela de pesquisa COMPLETA.**

**Visão Financeira C-Level v1 (17/jul):** `62ee12c` (tela interna própria
`/empresas/<id>/visao-financeira`; motor `src/financeiro/visao.py`; Camada 1
régua dos 3 termos + termo mais exposto sem input; Camada 2 5 inputs → 3 cenários
banda ±20%, Aquisição rotulada estimativa; 2 tabelas aditivas migration
`f4b5c6d7e8a9`; snapshot foto-imutável; classificado no `zerar_cliente`). Suíte
1606 verde. Live (`6c48af7..62ee12c`).

**Visão Financeira · duas lentes (17/jul):** `a3274f3` (frente Aquisição virou par
de duas lentes — relação-existente ratio-CX vs. reputação de entrada Vitrine;
"+Vitrine" era rótulo falso; frase de divergência determinística). Presentation
puro, sem migração. Suíte 1611 verde. Live.

**Visão Financeira · língua de CEO + drill (17/jul):** `f7572cc` (número cru →
barra+cor+rótulo; quarters → sparkline+tendência; cenários "se melhorar/atual/se
piorar"; "dá para recuperar melhorando"; R$ abreviado; reputação "Dividida"; drill
`<details>` "por que" com mecânica+elo+ponte, nunca promete resultado). Copy travada
por ANEXO VISUAL aprovado. Presentation puro, sem migração. Suíte 1618 verde. Live.

**Visão Financeira · bilhão + leitura (17/jul):** `ed6d0d9` (`moeda_abrev` escala
pra "R$ X,X bi" ≥1bi — cobre tela+cenários+síntese; leitura da lente
relação-existente parou de vazar a voz da Expansão → "Sua base é bem cuidada";
fallback de "Forte" neutralizado). Presentation puro. Suíte 1619 verde. Live.
**Visão Financeira C-Level COMPLETA** (v1 → duas lentes → língua de CEO+drill →
bilhão+leitura).

**Manual in-app · telas fora do Explorar (17/jul):** `68aa6d1` (bloco "Telas fora
do Explorar" em `docs/DESCRITIVO_EXPLORAR.md` — 6 seções novas: Visão Financeira,
Importar Verbatins, Importar Respostas, Criar e Revisar Pesquisa, Pessoa/Identidade,
Selo de Pendência por Fonte). Só docs, sem migração/seed. 20 testes do Manual
verdes. Live.

**Visão Financeira v2 · comparação (17/jul):** `116b244` (rota
`/visao-financeira/comparar?a=&b=`; seletor duplo com "estado atual" default;
`comparar_fotos`/`inputs_diff`/`leitura_delta` determinísticos; trava
relação×inputs; degradação elegante em foto velha). Sem migração. Suíte 1627
verde. Live. **Visão Financeira: v1 + v2(a) completas.**

**Prompt caching Sonnet (18/jul):** `a8ff881` (cache_control no system das 3
chamadas com prefixo ≥1024 tok — sugestões/anomalia/parecer; 4 deixadas de fora sem
inflar prompt; teste de identidade byte-a-byte do payload). Sem migração. Suíte 1634
verde. Live. **Corte #1 da frente de custo.**

**Cache do diagnóstico (18/jul):** `1afb286` (`cachear=True` na lambda default de
`leituras.py:284` — serve empresa E por-loja; medido 1362 tok com key de prod).
Suíte 1634 verde. Live. **Corte #1 COMPLETO: 4 prefixos Sonnet cacheados.**

**Fix on*= último resquício (18/jul):** `3f6fb0f` (nome do tema saiu do literal JS
pro `data-tema-nome` em `admin/temas.html:71`; padrão do `701a8a1`). Varredura
confirmou: era o ÚNICO de risco alto — família `on*=` com texto livre ZERADA.

**Hash-skip das Ações (18/jul):** `917a96e` (sha256 do contexto + prompt + modelo;
coluna `dados_hash`, migração `a1c2e3d4f5b6`; ORDER BY determinístico nos exemplos;
fim do delete-all → reconcílio. Prova: 0 LLM sem mudança, 1 LLM com 1 alvo alterado).
Suíte 1635 verde. Live. **Corte #2.**

**Gate cabeça×cauda (18/jul):** `3b1ea23` (split: cabeça classifica sempre, cauda
gateada por `n_pendente_cauda ≥ limiar`; `empresas.pos_coleta_limiar` default 10,
migração `b2d3f4a5c6e7`; selos só acendem no limiar; watchdog cobre cauda
interrompida). Suíte 1636 verde. Live. **Corte #4 — frente de custo COMPLETA.**

**Respondentes consolidados (19/jul):** `06ef85f` (anônimos numa linha; **trava do §7
corrigida em `retorno.py:676`** — Pessoa sem nome era rotulada anônima e perdia
clicabilidade). Presentation. Suíte 1651 verde. Live.

**Distribuição · Onda 2 (19/jul):** `54e609d` (lote de import desfazível pra todo
import; `importacao_lotes` + FK `import_lote_id` em 4 tabelas; migration
`d2e3f4a5b6c7`; split síncrono-quantitativo × assíncrono-narrativo; merge fora do
undo com aviso). Live (`06ef85f..54e609d`). **Frente de distribuição COMPLETA.**

**Três fixes de resposta (19/jul):** `cb7fe3e` (dedup com `pergunta_id` — parava de
perder resposta legítima no Excel; enunciado da pergunta no card; aviso de identidade
ignorada no Importar Verbatins). Suíte 1667 verde. Live (`54e609d..cb7fe3e`).

**Tema declarado na pergunta (19/jul):** `9894055` (campo `tema_declarado` +
vínculo com `bucket_chave` derivado e `origem='manual'`; Tema materializado no
aprovar; sugestão via geração. Prova: tema declarado vira alvo do gerador de ação).
Migration `e3f4a5b6c7d8`. Suíte 1676 verde. Live (`cb7fe3e..9894055`).

**Sugestão heurística de tema (19/jul):** `24494f7` (extrai o assunto do enunciado
por regra de texto, sem LLM; só preenche campo vazio, nunca sobrescreve; fecha o gap
da pergunta digitada sem tocar no juiz/`validacao_json`). Sem migração. Suíte 1682
verde. Live (`9894055..24494f7`).

**Chave CRM por empresa (19/jul):** `a550654` (completo
`a550654815646a4a6a73016a2b789bb05ab1539f`) — FF-merge de
`feat/id-cliente-por-empresa` sobre `24494f7`; tip = `test(identidade): cobertura da
chave por-empresa`. Coluna `PessoaIdentificador.empresa_id` + 2 índices parciais no
lugar da UNIQUE global; branch SQLite recriando a tabela via batch (a UNIQUE antiga
sobrevivia); 3 superfícies de exibição escopadas; SEM backfill (gate provou 0 CRM
legado de empresa real). Suíte 1689 verde. Live (`24494f7..a550654`, `/healthz`
estável). **Pós-merge em prod:** delete guardado de 35 identificadores CRM legado
(todos lab) → wipe 18/19 → CRM restante 0 → `CRM-100` @18 e @19 = Pessoas 164/165
distintas ✅.

**Unificação do gargalo (02/ago):** `6094c3e` (aba Temas e capa do PDF de
Governança passam a usar `gargalo_sequencial`; cálculo sobe para o caller e
`_montar_mapa_lastro` vira renderizador puro; estado vazio explícito em
`_mapa_lastro.html` + `explorar_temas.html`; guarda Proximity na capa).
Gate em prod antes do merge: mudam 4, 17 e 20 — todas pilar-falso→None; 16
protegida. Suíte 1695 verde. Sem migração. Live.

**Janela da coleta no Parecer (02/ago):** `4b7479d`
(`4b7479dc41404f63c8541741c6d66a2536b8240e`) — helper `_janela_ra` (min/max de
`Caso.criado_em_origem` sobre fonte RA) + linha determinística
`parecer.html:162`. Prosa Sonnet da abertura ficou sem o período por decisão
(regen vetada). Suíte 1697 verde. Sem migração. Live (`6094c3e..4b7479d`).

**Vitrine · RA informativo (03/ago):** `7b918b4`
(`7b918b46cf27718002b78236dad0d07a778b4e84`) — `_sinal` ganha `estilo_neutro`
(display-only); nota_ra renderiza neutro mantendo `status` e corte 4,5 para o
veredito a jusante; response_rate re-rotulado (sai "RA oficial"); data do
snapshot ao lado do volume. Downstream intacto (0 linhas). Teste novo trava
display×veredito. Suíte 1698 verde. Sem migração. Live (`4b7479d..7b918b4`).

**Copy dos cards do Painel (03/ago):** `9e0b51e`
(`9e0b51ead428261b844c06c85109f92a468aa67a`) — Índice Geral e Proximity Geral
perdem o vocabulário de gargalo; frase final DERIVADA do dado (pilar + valor),
condicional ao binding em ambos. `_pilar_binding_proximity` novo; view expõe
`proximity_pilares_escopo` ao card. Cálculo intocado. Suíte 1707 verde. Sem
migração. Live (`7b918b4..9e0b51e`).

**Copy por variante nos 6 cards do Painel (03/ago):** `f54df95`
(`f54df95feceb484adfb0e710afe25d66e2bd4b38`) — copy dos 5 cards vira variante
por faixa (Índice preservado); guard T1 `previsibilidade_medida` (fim do 70,0
default exibido como medição); guard T2 `concentracao_n_lojas` +
`CONCENTRACAO_MIN_LOJAS_LEITURA=10`; faixa+cor da Previsibilidade ligadas no
card de empresa; estados computados no view. Cálculo intocado. Gate do piso:
zona 6-9 vazia. Suíte 1712 verde. Sem migração. Live (`9e0b51e..f54df95`).

**REFORMA DA COLETA DE RA (06-07/ago) — 11 SHAs em sequência:**
`a579b72` modo padrão (Fonte.ra_modo + guard anti-clobber + rota única) ·
`2aac098` card do cap (cap editável, 0=não coletar, piso 30) ·
`e20430a` botão coletar aberturas + cap recomendado ·
`c236e32` controle de repetição (confirm de frescor + custo gravado) ·
`0c619c0` capacidade do cron semanal (SEM render.yaml — inerte) ·
`ffb9783` legibilidade do card ·
`fe8e106` aposentar ra_janela_meses ·
`7456d30` gate de maturidade na taxa de resposta ·
`3f789e7` a régua na aba RA ·
`ef0d6c8` instrumentar crons pagos + reaper no watchdog ·
`223e809` (`223e809bd2c7e9bc4bd1dac8e662254f7daa1ae8`) falha visível: aviso no
card + painel no Monitoramento + fix do `desde`.
Suíte 1753 → **1777**. Nenhuma migração exceto `a579b72` (aditiva).
Nenhum serviço de cron novo. Live.

**Realinhamento das réguas (07-08/ago):** `3cf412f` (Índice Geral —
`_normalizar_indice` por partes ancorada na régua de ratio no lugar do `×2`;
`_base_indice` como fonte única; flag `indice_geral_governado_pelo_pior` no
lugar da aritmética em Jinja; faixas intocadas. Suíte 1779) ·
`90b9fb8` (Previsibilidade empresa — sem `pct_conversíveis`, `min(CV,1)` sem o
`/2`, renormalização sobre eixos com base, None quando nenhum é medível; faixas
intocadas. Suíte 1780). Sem migração. Live.

**Previsibilidade LOJA (08/ago):** `cf0ed30` — mesmo `/2` removido
(`metricas.py:100`); corte de selo intocado; recompute explícito obrigatório
(303 escopos). Suíte 1780. Sem migração. Live.

**Índice PDPA + Teto do Lastro (08-09/ago):** `4744c9f` (helper `indice_pdpa`,
banner-manchete no Painel, rename de exibição, prompts de LLM, glossário,
blocklist) · `11996f3` (doc-sync: o `/manual` deixa de mentir) · `601807f`
(Leaderboard ordena e exibe o PDPA; header "Ranking de Lojas") ·
`6c06f37` (`6c06f372c7fdb678abf333c9202bdf1df0f56383` — Trajetória: motor +
guard de frescor, dormante por desenho). Suíte 1783 → 1790. Sem migração. Live.

**Lente de Governança + Proximity (09/ago):** `6240182` (Fatia 2 — reorg nas 3
perguntas do board: Risco/Controle/Alocação; Base×Topo + frase de Dependência
Humana; radar demovido a drill com fonte trocada para ratio) · `3a8a503`
(Fatia 3 — reconciliação de `PENDENCIAS_TECNICAS.md` e `BLOCO_LG.md`) ·
`ca71007` (Proximity agregado eliminado; −398/+193; DELETE de 378 linhas
agregadas pós-deploy). Suíte 1786. Sem migração. Live.

**Régua / sem_lastro / nota-pesada (09/ago):** `b83fee7` (sem_lastro fora dos
dois eixos da Previsibilidade + card do pilar honesto; cálculo live, sem
recompute) · `7042697` (badge de nota-pesada no Confronto Visual, display-only).
Suíte 1788. Sem migração. Live.

**Temas + horizontes (09/ago):** `7cc7bc8` (piso de 10 verbatins por tema +
banner declarando o que foi ocultado; a fusão de homônimos fechou vazia — já
existia em toda superfície viva) · `ca2e970` + `b403a69` (Previsibilidade em 12
meses nos dois eixos, corte determinístico, âncora em MAX(data); declaração de
horizonte por seção; DESCRITIVO junto no mesmo commit). Recompute de 303
escopos executado. Suíte 1790. Sem migração. Live.

**Ratios incrementais + gate de material (09/ago):** `291da89` (janela de 24
meses + incremental por meses tocados, cobrindo coleta E reclassificação +
bulk insert + auto-poda; 1,68M → 2.520 linhas/coleta) · `fd4f9e2` (gate único
de 10 governando cauda e warm no caminho automático; `force` sai dos dois crons
de coleta e fica no watchdog/manual/reprocessar). Suíte 1793. Sem migração.
Live.

**Concentração e Gini em 6 meses (09/ago):** `53855ba` — janela direto do
Verbatim (sem migração; a premissa de "exige schema" estava errada), âncora em
MAX(data), constante e helper dedicados para não quebrar a taxa de resposta do
RA. Recompute de governança executado. Live.

**Falha sistêmica de bucket (09/ago):** `9ac5105` — rotulador distingue
`RotulagemInfraError` de descarte limpo (a raiz era um `except: return None`);
guard ≥5 e >50% por rodada; sinaliza via `pos_coleta_status` e o painel de
falhas ganha 2º source com selo próprio. Suíte 1799. Sem migração. Live.

**Higiene (09/ago):** `287bcc3` — 108 `print` → logging centralizado com níveis
revisados à mão; `_check_acesso` NÃO removido (é gate de autorização
por-empresa, load-bearing em 2 rotas) — docstring e a nota errada do PENDENCIAS
corrigidos. Suíte 1799. Sem migração. Live.

**Jornada do Cliente (20/ago):** `2a101fd` (schema + classificador + leitura) ·
`c1b4fbe` (tela admin de config — item do escopo que faltou na 1ª fatia) ·
`e7356da` (comando de backfill com dry-run/limite/max-usd) · `b11f1b3` (matriz
por pilar) · `ea9b81e`/`7ae8082`/`2562b5b` (linha auditável, reconciliação do
sem_lastro, glossário, layout). Backfill de 4.776 verbatins por ~US$ 1,50.
Suíte 1802 → **1838**. Live.

Base anterior (10/jul e antes): prod evoluiu de ~7bff7f9. Para o histórico
detalhado das frentes antigas (RA dois-modos, Parecer, Vitrine, Índice de
Propagação, ORIGEM), ver as versões anteriores deste documento / transcripts.

**Aba Perguntas · exibição (21/ago):** `b966245` — corte em fronteira de palavra
(7 células, não 4); Q19 INFERIDO → LACUNA com motivo; `LINK_LABEL` traduz slug
("ver em evolucao" → "aprofundar em Evolução"). Suíte 1857. Live.

**Staleness canonizada (21/ago):** `2577dd8` (probe read-only) → `df15a31`
(Fatia 3: `leitura_stale` canônica; Resumo Executivo e Diagnóstico Pontual
bloqueiam; ✨ IA omite; Plano marca) → `1cb47b4` (Fatia 3B: Plano Executivo e
Parecer/Ato 4 no mesmo gate, escopo real por entregável; contexto do LLM filtra
ação stale) → `420efc3` (Fatia 4: `dados_hash` NULL vira stale nos três pontos;
`motivo_stale` com `sem_hash` × `divergente`; Q16 em escopo empresa-wide estrito;
sem backfill, decisão travada em código). Suíte 1857 → 1864. Sem migração. Live.

**Fatia 5 · o gargalo na aba Perguntas (21/ago):** `2fba18d` (3 commits:
`gargalo_sequencial` em `sig` ao lado de `pior`; Q16/Q17/Q22 com os dois eixos;
Q5 distribuição de lastro + origem; Q6 `compor_cenario` com seleção por FAIXA
(fix — `prioridade=="alto"` engolia subpilar saudável); Q14 com concentração de
fonte; Q1 exige cruzamento de faixa; Q4 = maior volume entre os de prioridade
alta). Suíte 1864. Sem migração. Live.

**Fatia 6 · Parecer, camada $0 (22/ago):** `46812c7` — Ato 3 anota o elo travado
(faixa crítico/fraco do pilar-gargalo, não "menor ratio"); "n dos m da sonda — de
12 do método"; `responde_base` → base madura + bloco de reconciliação; valência
vira trava na citação. `_facts_sintese` byte-congelado → **zero re-síntese paga**.
Suíte 1867. Live.

**Passo 2 · a prosa do Parecer (22/ago · PAGO):** `55cd2f5` — `_facts_sintese`
ganha ferida (agregado, não peso-RA) + `elo_travado` + `coincide_com_ferida`;
prompt v1.7 → **v1.8**; guards de não-promessa, de dois-eixos-nunca-colados, de
vitrine-como-fato e de vocabulário reservado; `fecho` reescrito. Custo: R$ 0,09
por síntese, ~R$ 0,34 no teto (3 pareceres cacheados re-sintetizam na 1ª
abertura). Validado por preview real da Localiza antes do merge. Suíte 1868. Live.

**Fatia 7 · a ferida interna do pilar (22/ago):** `676b9df` — 3 commits:
`pilares_com_ferida_interna(piso=30)` canônica + superfícies (Teto do Lastro,
Governança CONTROLE com as duas compensações distintas, radar, Mapa) · impressos
(Resumo + Diagnóstico Pontual) · helper `virg` e correção do decimal-ponto
preexistente nos componentes tocados. Suíte 1869. Sem migração. Live.

**Fatia 8 · três camadas da mesma régua (22/ago):** `4e8baea` — `eh_elo_travado`
canônica (grão subpilar) delegada por `_rung` e pelos dois Confrontos ·
`montar_lastro()` builder editorial único · sweep de `virg` + acentos na exibição ·
janela real no lugar de "180 dias" · B4 fontes "cadastradas" · callout da Fatia 7
no PDF da Governança · `abaixo_do_empate` substituindo 4 réguas escritas em rótulo.
Suíte 1871. Sem migração. Live.

**Fatia 9 · a leitura no topo (24/ago):** `d44c9de` — `montar_leitura_topo` (peça
própria, casa neutra, 4 eixos, determinística) · `ferida_de_agg` canônica com o
Parecer delegando · `_eixos_leitura` como fonte única das duas superfícies ·
reputação em IA com um critério só (âncora no detrator) · piso do render no núcleo
· Q11 larga a re-identificação. Custo R$ 0,00 (sem bump de `PROMPT_SINTESE_VER`).
Suíte 1878. Live.

**Fatia 10 · a aba Perguntas fechada (24/ago):** `de16101` — as células apontam e
o topo explica (Q16/Q17/Q11/Q22) · critério único de nomeação com `sig["pior"]`
removido · Q2 declarando volume × taxa · quatro células enriquecidas a $0 (Q3, Q23,
Q24, Q2) · Q1 distinguindo coleta de não-coleta · `virg` na aba + twin do
`diagnostico_longitudinal`. Suíte 1881. Live.
