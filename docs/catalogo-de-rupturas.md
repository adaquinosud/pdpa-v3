# O catálogo de rupturas: os doze, pelos dois lados

Rascunho escrito em 26/11/2026, a pedido do Alexandre. É o capítulo 18 que o rupturas-o-lado-de-fora.md descreve e que nunca foi escrito.

**Estado em 27/11/2026.** O Alexandre leu e aprovou a forma e as linhas. Ordem de trabalho que ele definiu: primeiro rodar os dados da Carbel contra estas linhas e avaliar a formação dos assuntos; depois o segundo ponto, registrado no item 4 do fim deste documento. Nada é implementado antes disso.

**Fonte única.** Este arquivo é a fonte do catálogo; o painel do claude.ai só aponta para cá (decisão de 27/11).

**O que este documento é.** A lista de assuntos de cada subpilar, em língua de cliente, pelos dois lados: como a expectativa quebra e como ela é cumprida. Ela sai do subpilar, não da base de nenhuma empresa. Por isso vale para qualquer negócio e não precisa de catálogo por cliente.

**O que este documento não é.** Não é medição. A especificação manda extrair a expectativa de cem manifestações reais de forma cega, sem ver os doze subpilares, justamente para o teste provar algo. Isso continua desenhado e não executado. Aqui é redação a partir do que já estava escrito: a frase da expectativa e a pergunta que nomeia a ruptura, as duas do doze-perguntas-lado-de-fora.md, mais a forma modelo de Mutualidade.

**Material que falta cruzar.** A biblioteca de 96 frases do Alexandre (11/10/2026, "Biblioteca de frases — avaliador de documentos") não está neste painel. São oito frases por subpilar, doze de doze, e o rupturas-o-lado-de-fora.md registra que boa parte delas já é ruptura vista do avesso. Virar aquilo para a voz do cliente é redação, não invenção. Antes de qualquer uso em produção, as 96 precisam ser abertas pelo Code e cruzadas com as linhas abaixo, para achar o que falta aqui e podar o que não viaja, como as 87 marcas foram podadas.

**Estado em 28/11/2026.** 84 linhas (49 de quebra, 35 de cumprimento), aprovadas pelo Alexandre depois das medições 6 a 9 e do teste das regras do classificador. Mudanças desde as 91 de 27/11:

- apagadas (7): P2 «Você teve que voltar mais de uma vez pela mesma coisa.»; D1 «Você ficou esperando uma resposta que não veio.»; Pa1 «O que te ofereceram servia a eles, não a você.»; Pa1 «Alguém assumiu o seu problema como se fosse dele.»; Pa1 «Quem te atendeu resolveu com você, sem te passar para outra pessoa.»; A1 «Você teve que justificar a escolha para alguém.»; A2 «Você saiu de lá entendendo melhor do que quando chegou.» (zero falso: a primeira linha de cumprimento de A2 diz a mesma coisa);
- texto novo (5): D1 «Você conseguiu o que precisava pelo caminho mais fácil para você.»; D2 «Você foi mandado de um lugar para outro com o seu problema e ninguém assumiu.»; Pa2 «Quando você precisou de uma folga, virou exceção difícil. Quando eles precisaram, virou compreensão.»; Pa2 «O que eles economizaram com você nunca chegou até você.»; Pa2 «O que eles economizaram com você chegou até você.»;
- movida (1): «Entregaram antes do prazo que tinham dado.» sai de P2 e vai para D2 (prazo é Eficácia, decisão de 28/11).

**Estado em 30/11/2026.** 85 linhas (51 de quebra, 34 de cumprimento), aprovadas pelo Alexandre depois de rever as 84 com a Carbel virada. Mudanças:

- Pa2 ganha duas linhas de quebra (códigos Pa2-Q5 e Pa2-Q6): «O dinheiro que eles tinham que te devolver demorou a chegar.» e «Você entregou uma coisa sua e ela voltou pior do que estava.». Motivo: na Carbel, as críticas de Pa2 em "não cabe" eram 45 de 78 no período todo, e 19 de 23 na janela da tela;
- Pa1 troca a linha da espera: sai «Tinha gente disponível e nenhuma delas veio até você.» (código Pa1-Q2, aposentado), entra «Você esperou para ser atendido mesmo estando lá.» (código novo, Pa1-Q7). É troca e não soma: a linha larga ao lado da antiga criaria zero falso na antiga;
- A3 perde «Te disseram para não fazer algo que você estava decidido a fazer.» (código A3-C3, aposentado), que repetia a primeira linha de cumprimento.

Códigos aposentados não voltam. O tema deles fica inativo com o nome antigo; os comentários das posições afetadas são encaixados de novo.

**O classificador segue as mesmas fronteiras.** Desde 28/11 o prompt do classificador (v3.4, `src/classifier/prompts/classifier_v3_prompt.md`) tem quatro regras alinhadas a este catálogo: o nome de funcionário decide o tipo e não o subpilar; estar no lugar é Pa1 e chegar de fora é D1 (espera sem canal citado é presencial); não conseguir falar é D1 e não receber notícia é D2; prazo e horário descumpridos são D2. Quem decide posição e tipo é o classificador; o encaixe não contesta (decisão do Alexandre, 28/11).

**Código fixo por linha.** Na construção, cada linha tem um código que nunca muda e nunca é reaproveitado. Linha apagada deixa buraco na numeração; linha nova pega código novo. Reaproveitar código faria uma linha nova herdar o histórico de outra.

**O encaixe (aprovado em 28/11, ainda não construído).** O comentário chega com a posição e o tipo dados pelo classificador; o encaixe recebe só as linhas daquela posição e daquele lado (promotor → cumprimento, detrator → quebra; conversível e inativo ficam fora) e devolve um código. Texto do prompt, como rodou no teste de 28/11:

> Você encaixa comentários de clientes numa LISTA FIXA de linhas. Cada linha descreve, na voz do cliente, uma forma de uma expectativa ser quebrada ou cumprida. Cada comentário vem com id e texto.
>
> Linhas (código · linha): {as linhas da posição e do lado}
>
> Para cada comentário, escolha UM destino:
> - o código da linha que descreve o que o comentário conta. A linha que descreve o que aconteceu tem prioridade, mesmo quando o comentário também diz "ótimo atendimento" ou "péssimo atendimento";
> - a linha genérica só quando nenhuma outra linha descreve o comentário;
> - "sem_assunto" só quando o comentário não fala do atendimento nem do que aconteceu ("recomendo", "ótimo", "nota 10");
> - "nao_cabe" quando o comentário conta o que aconteceu, mas nenhuma linha descreve isso. Não force.
>
> Responda só com JSON, sem texto fora dele.

A resposta com o texto da linha no lugar do código é aceita como o código dela (na medição 9, as 80 respostas inválidas eram isso).

**Em aberto (decisão do Alexandre):** onde a linha genérica de elogio fica na tela (item 7 do painel). A espera simples na loja ganhou linha própria em 30/11 (abaixo).

## A forma

Quatro partes, do rupturas-o-lado-de-fora.md:

1. o nome do subpilar;
2. a expectativa, numa frase na primeira pessoa do cliente;
3. as rupturas conhecidas, em segunda pessoa;
4. a pergunta que nomeia a ruptura.

Este documento acrescenta a quinta: como ela é cumprida, também em segunda pessoa, que é o lado do promotor. Sem isso o catálogo só serve para crítica, e três quartos do que a Carbel recebe é elogio.

## As cinco regras que decidem se uma linha entra

**Viaja.** A linha tem que funcionar para banco, clínica, hotel e concessionária sem trocar uma palavra. "Você foi medido pela sua aparência antes de ser atendido" passa. "Revisão na oficina" não passa: é lugar, não expectativa. Este teste se roda lendo, sem modelo e sem custo.

**Uma posição por linha.** Se um comentário real pode cair em duas posições pela mesma linha, a linha não discrimina e tem que ser reescrita. É o critério 5 do doze-perguntas-lado-de-fora.md.

**Elogio não pode ser problema.** Uma linha de quebra nunca pode ser escrita de um jeito que um elogio caia nela, porque isso seria o app corrigindo o cliente sobre a própria experiência dele. Era o caso da linha de Consistência. Quando a fragilidade existe dentro de um elogio, ela se lê na leitura de perfil, não no catálogo. (Decisão do Alexandre, 27/11.)

**O elogio genérico tem casa própria.** "Ótimo atendimento do Fulano" tem atendimento no meio, e isso é informação, não ruído. Ele vai para "Você foi bem atendido" em vez de ser empurrado para linhas que o texto não sustenta. Isso é o que destrava o item 4: as outras linhas de cumprimento voltam a poder chegar a zero. (Decisão do Alexandre, 27/11.) A crítica genérica tem a casa equivalente, "Você foi mal atendido", para o catálogo não ser assimétrico sem razão.

**Estar no lugar é Empatia; chegar de fora é Acessibilidade.** Se o cliente entrou, tinha que ter alguém lá, senão estaria fechado. Então não ser atendido estando presente nunca é falta de acesso: é Empatia Comercial. As linhas de Acessibilidade dizem que o cliente estava de fora. É esta regra que separa D1 de Pa1, que a reescrita de linha sozinha não separou na medição 7. (Decisão do Alexandre, 27/11.)

## Precisão

### P1 · Calibração da Promessa

"O que me venderam é o que eu vou receber."

**Como ela quebra**

- Você descobriu depois que o que te venderam não era o que você ia receber.
- Apareceu um custo que ninguém tinha falado antes de você fechar.
- O que estava incluído quando você fechou deixou de estar.
- Você teve que provar o que tinham te prometido.

**Como ela é cumprida**

- Chegou exatamente o que tinham dito que ia chegar.
- Você não teve surpresa nenhuma depois de fechar.
- Quem te atendeu disse também o que não estava incluído.

**Pergunta.** Contrato: do que te prometeram quando fechou, o que não aconteceu? Consumo: o que te disseram que estava incluído e não estava?

### P2 · Qualidade da Entrega

"O que chega está no padrão que me mostraram."

**Como ela quebra**

- O que chegou não era o que tinham te mostrado.
- Você aceitou assim mesmo, sem reclamar, porque reclamar daria mais trabalho.
- Veio com algo faltando e você só percebeu depois.

**Como ela é cumprida**

- O que chegou estava do jeito que tinham mostrado.
- Ficou pronto de primeira, sem você precisar voltar.

**Pergunta.** Contrato: da última entrega, o que você aceitou assim mesmo, sem reclamar? Consumo: da última vez que você usou, o que você aceitou assim mesmo, sem reclamar?

### P3 · Consistência ao Longo do Tempo

"Vai ser assim da próxima vez também."

**Como ela quebra**

- Dependeu de quem te atendeu.
- Foi bom uma vez e ruim na seguinte, sem você ter mudado nada.
- Cada vez que você volta, a regra é outra.
- Já tentou ser atendido por outra pessoa de lá e não foi igual.

**Como ela é cumprida**

- Foi igual às outras vezes.
- Qualquer pessoa de lá te atendeu do mesmo jeito.
- Você já sabe o que esperar quando procura eles.

**Pergunta.** Depende de quem te atende?

## Disponibilidade

### D1 · Acessibilidade

"Quando eu precisar, eu consigo chegar em alguém."

**Como ela quebra**

- Você tentou falar com eles sem estar lá e não chegou em ninguém.
- Você tentou por mais de um caminho e nenhum funcionou.
- Você mandou mensagem e ninguém respondeu.

**Como ela é cumprida**

- Você conseguiu falar com alguém sem precisar ir até lá.
- Alguém te respondeu no mesmo dia.
- Você conseguiu o que precisava pelo caminho mais fácil para você.

**Pergunta.** Da última vez que você precisou falar com uma pessoa, conseguiu?

### D2 · Eficácia Operacional

"Quando dá errado, alguém resolve."

**Como ela quebra**

- O seu problema foi respondido, mas não foi resolvido.
- Você contou a mesma história para três pessoas diferentes.
- Você foi mandado de um lugar para outro com o seu problema e ninguém assumiu.
- Voltou a acontecer depois de te dizerem que estava resolvido.
- Levaram mais tempo do que tinham dito.
- Ninguém te deu notícia enquanto o seu problema estava com eles.

**Como ela é cumprida**

- Deu errado e alguém resolveu sem você precisar insistir.
- A primeira pessoa que te atendeu resolveu.
- Resolveram e te avisaram que estava resolvido.
- Entregaram antes do prazo que tinham dado.

**Pergunta.** O seu último problema foi resolvido, ou só respondido?

### D3 · Proatividade Estruturada

"Se algo mudar, eles me avisam antes de eu descobrir."

**Como ela quebra**

- Você descobriu sozinho que algo tinha mudado.
- Você soube pelo problema, não pelo aviso.
- Avisaram depois que já não dava para fazer nada.
- Você perguntou, e só então te contaram.

**Como ela é cumprida**

- Te avisaram antes de você perceber.
- Te procuraram para falar de algo que você ainda não tinha notado.
- Avisaram em tempo de você decidir.

**Pergunta.** Da última vez que deu problema, como você ficou sabendo?

## Parceria

### Pa1 · Empatia Comercial

"Eles entendem o que isso significa do meu lado."

**Como ela quebra**

- Você foi medido pela sua aparência antes de ser atendido.
- Você esperou para ser atendido mesmo estando lá.
- Você teve a sensação de pedir um favor por algo que ia pagar.
- O interesse por você mudou quando ficou claro quanto você ia gastar.
- Você foi mandado para outra pessoa em vez de ser atendido por quem estava na sua frente.
- Você foi mal atendido.

**Como ela é cumprida**

- Alguém fez mais do que precisava fazer por você.
- Você foi tratado como pessoa, não como mais um da fila.
- Você foi bem atendido.

**Pergunta.** Contrato: quando você escala, quem responde, e o que dizem de fato? Consumo: você já teve que explicar por que aquilo era urgente para você?

### Pa2 · Mutualidade

"Eu posso pedir sem que isso me custe algo."

**Como ela quebra** (as quatro primeiras são do Alexandre, no documento original)

- Você deixou de pedir algo, por achar que a resposta seria não.
- Toda flexibilidade vem de um lado só, e é sempre o seu.
- Quando você precisou de uma folga, virou exceção difícil. Quando eles precisaram, virou compreensão.
- O que eles economizaram com você nunca chegou até você.
- O dinheiro que eles tinham que te devolver demorou a chegar.
- Você entregou uma coisa sua e ela voltou pior do que estava.

**Como ela é cumprida**

- Você pediu uma exceção e conseguiu, sem que isso te custasse depois.
- Eles cederam em algo sem você ter que negociar.
- O que eles economizaram com você chegou até você.

**Pergunta.** O que você deixou de pedir, por achar que a resposta seria não?

### Pa3 · Comprometimento Relacional

"Depois de fechado, eles continuam aqui."

**Como ela quebra**

- Depois de fechar, quem te atendia desapareceu.
- Você teve que explicar tudo de novo, do começo.
- Eles só te procuram quando é para vender outra coisa.
- Você virou um número depois que o negócio foi feito.

**Como ela é cumprida**

- Quando você voltou, sabiam quem você era.
- A mesma pessoa continuou te atendendo depois da venda.
- Te procuraram sem ser para vender nada.

**Pergunta.** Contrato: ainda tem alguém lá que te conhece sem você ter que explicar tudo de novo? Consumo: quando você volta, eles sabem quem você é?

## Aconselhamento

### A1 · Exemplo

"Escolher eles é uma decisão que eu defendo."

**Como ela quebra**

- Você hesitou quando te perguntaram por que escolheu eles.
- Você deixou de recomendar para não se comprometer.
- Você se arrependeu da escolha e não contou para ninguém.

**Como ela é cumprida**

- Você recomendou para alguém sem ninguém pedir.
- Você responderia na hora por que continua com eles.
- Você defendeu a escolha quando alguém questionou.

**Pergunta.** Se te perguntassem por que você continua com eles, você responderia na hora?

### A2 · Orientação

"Eles sabem do assunto mais do que eu."

**Como ela quebra**

- Você sabia mais do assunto que quem te atendeu.
- Você teve que pesquisar sozinho o que eles deviam ter explicado.
- Te responderam com o que estava no papel, não com o que você precisava saber.
- Te explicaram só depois que deu errado.

**Como ela é cumprida**

- Te explicaram algo que você ainda não sabia.
- Alguém te ensinou sem você ter perguntado.

**Pergunta.** Quando foi a última vez que eles te explicaram algo que você já não sabia?

### A3 · Recomendação Proativa

"Eles me dizem para onde ir antes de eu pedir."

**Como ela quebra**

- Você pediu algo que não ia resolver, e eles venderam de qualquer jeito.
- Ninguém te disse que havia um caminho melhor.
- Você só soube da opção melhor depois de ter escolhido.
- Eles te ofereceram o que era melhor para eles.

**Como ela é cumprida**

- Te disseram que o que você pediu não ia resolver.
- Te indicaram um caminho mais barato do que o que você ia levar.

**Pergunta.** Eles já te disseram que o que você pediu não ia resolver?

## Quatro coisas que precisam de decisão, e não foram resolvidas aqui

**1. A colisão entre D1 e Pa1.** É a mais provável de todas, e já apareceu em dado real. Na medição de 26/11, das 21 críticas marcadas como trato que caíram em "abordagem na chegada à loja" dentro de Empatia Comercial, assunto que teve 24 críticas no total, uma leitura a olho encontrou cerca de 16 que não falam de mau trato e sim de ninguém ter atendido: "ninguém veio atender", "parecia que eu era invisível", "30 minutos em pé". Duas eram de telefone. "Conseguir ser atendido" é Disponibilidade. As linhas deste documento tentam separar: D1 é não alcançar ninguém, Pa1 é estar ali e não ser reconhecido como pessoa. Se na prática os comentários continuarem caindo nos dois, a separação está no classificador e não no catálogo, e isso é a pergunta já aberta na especificação da tela de leitura: as doze posições são preenchidas por expectativa ou por tema.

**2. A tensão registrada em Pa2.** A frase da expectativa é sobre reciprocidade ("eu posso pedir sem que isso me custe algo"), e o nome que aparece no painel em língua de cliente é "valer o que custa", que é sobre dinheiro. O rupturas-o-lado-de-fora.md já registrou o achado de 23/10: as oito marcas de Mutualidade são sobre dinheiro declarado num documento, e as quatro rupturas são sobre reciprocidade numa relação, e nenhuma das quatro cai em nenhuma das oito. Este documento ficou com a reciprocidade, que é a frase da expectativa. Se o painel vai continuar dizendo "valer o que custa", os dois textos estão falando de coisas diferentes na mesma posição.

**3. O que acontece com as ações de venda.** A identidade da ação é empresa mais nome mais tipo, e trocar o nome do assunto faz o passo das ações apagar a ação velha e gerar outra, paga. Na Carbel são 23 ações gravadas hoje. O tamanho disso o Code mede.

**4. A linha de "como é cumprida" que fica sem comentário nenhum.** Achado do Alexandre em 27/11, parado por decisão dele até a formação dos assuntos ser avaliada. Linha de cumprimento com zero comentário não é falta de dado: é posição que a empresa não está ocupando. O cliente nunca teve aquilo daquela empresa, então não tem o que dizer.

Isso é a mesma leitura das três regiões, que já tem regra e piso escritos no leitura-de-perfil-e-as-tres-regioes.md e na tela-de-leitura-especificacao.md: o zero se lê como espaço e não como falta, "criar" só pode ser dito com teto de ausência abaixo de 5%, o que exige N de 59 no escopo, e por isso "criar" é leitura de empresa e não de loja. O que o catálogo acrescenta é a granularidade: hoje a leitura de espaço existe por posição, e com as linhas ela passa a existir por linha de cumprimento dentro da posição. Dizer "nenhum cliente desta empresa já disse que alguém fez mais do que precisava" é mais acionável que dizer que a posição está vazia.

**Ressalva do Code, de 27/11, que entra escrita junto de todo zero:** linha com zero tem duas leituras e a medição não separa as duas. Ou a empresa não ocupa aquela posição, ou ninguém escreve sobre aquilo na fonte. A base da Carbel é quase toda Google e Reclame Aqui, onde quase ninguém elogia o que funciona sem atrito. É o mesmo viés de fonte registrado em 08/11.

Antes de usar isso é preciso resolver duas coisas, nenhuma delas resolvida aqui: se o piso de 59 vale por linha ou só por posição, e o que a lista fechada faz com o zero, porque o encaixe forçado medido em 26/11 enche linha que talvez devesse ficar vazia. Os dois são pergunta para o Code, depois da medição da formação.
