# PARECER §8 — CAMADA TEMPORAL NA ENTRADA: “A ACONTECER / PRÓXIMOS DIAS”
## Equipa A Linha da Fé · Etapa A — avaliação apenas
### Diretor-Geral (Agente 0), com os Agentes 1, 4, 5, 6, 7 e 8

**Data:** 5 de dezembro de 2026  
**Origem:** observação directa do proprietário, 5/dez/2026, ~10:01.  
**Estado:** parecer entregue; **nenhuma implementação feita nem autorizada por este documento**.

---

## PROPOSTA DO PROPRIETÁRIO

Nas palavras dele, em sentido literal:

> “Só falta organizar melhor as info — se eu entrar, não encontro de cara uma coisa que está bem aí para acontecer.”

A equipa interpreta a proposta como a criação, perto do topo da página inicial, de uma camada visível de orientação temporal — por exemplo **“A acontecer / Próximos dias”** — que responda imediatamente a três perguntas do leitor:

1. **O que está a decorrer agora?**
2. **O que acontece nos próximos dias?**
3. **Onde clico para participar, rezar ou ler?**

Exemplo do que deveria ser evidente hoje, 5 de dezembro de 2026:

- **Oração/Novena de Santo André — a decorrer até 24/dez**;
- **Imaculada Conceição — terça-feira, 8/dez** (com a véspera editorial a 7/dez);
- **Nossa Senhora de Guadalupe — sábado, 12/dez** (com a peça editorial prevista para a véspera, 11/dez);
- **Coleta da Campanha para a Evangelização da CNBB — 12–13/dez**, se confirmada na fonte institucional para este ano;
- **Novena de Natal — começa quarta-feira, 16/dez e vai até 24/dez**.

Não se trata de criar conteúdo novo: trata-se de tornar visível, na entrada, conteúdo e datas que a casa já possui, mas que hoje estão dispersos pelo carrossel, pela secção de datas, pelo calendário e pela página das novenas.

## ESPECIALISTAS CONSULTADOS

- **1 — Pesquisador Bíblico e Exegético / calendário litúrgico:** natureza e hierarquia dos itens — solenidade, festa, prática devocional, campanha institucional — e distinção entre data litúrgica, intervalo de oração e data editorial.
- **4 — Editor-Chefe e Revisor Científico:** exactidão dos títulos, rótulos e destinos; prevenção de promessas ou classificações erradas; regra de confirmação anual para campanhas.
- **5 — Designer de Experiência / Recursos Visuais:** colocação, hierarquia visual, leitura em telemóvel, número máximo de itens e relação com o hero e com o carrossel.
- **6 — Arquiteto Digital / Web / SEO:** viabilidade no site estático actual, reutilização do calendário existente, risco de duplicar dados, acessibilidade, desempenho e manutenção.
- **7 — Diretor de Marketing e Estratégia de Conteúdo:** utilidade da agenda como serviço recorrente e como ponte para conteúdos sazonais já aprovados, sem a transformar em publicidade.
- **8 — Especialista em Crescimento e Aquisição de Audiência:** valor para leitores que regressam e para partilha oportuna; limites da proposta — ela melhora a orientação de quem já chega, não substitui a descoberta externa.
- **0 — Diretor-Geral:** consolidação, classificação na fila e recomendação.

## PARECER TÉCNICO

### 1. Diagnóstico medido no site actual

A observação do proprietário é confirmada pela estrutura actual da home:

- A secção **Destaques do mundo católico** aparece depois do hero, mas funciona como **carrossel de 14 slides**, dos quais só um está visível de cada vez.
- O slide litúrgico **“Começou o Advento” é o 8.º**; o **“Santo do dia” é o 14.º**. Um acontecimento iminente pode, portanto, estar presente no site e mesmo assim não ser encontrado “de cara”.
- O carrossel mistura géneros diferentes: notícias do Papa, livro, curso, páginas permanentes, tempo litúrgico e santo do dia. É uma montra editorial, não um índice temporal.
- A secção **Datas comemorativas** já calcula uma **“Próxima data”**, mas está enterrada muito abaixo na página, mostra **um só item**, baseia-se nos cartões fixos dessa secção e não representa intervalos em curso, práticas de vários dias nem campanhas institucionais.
- O **Calendário cristão** já possui dados de festas fixas e funções para datas móveis, mas também está longe da entrada e exige navegação/interacção. Além disso, as funções estão encapsuladas no script dessa secção: reutilizá-las na entrada exige partilhar/extrair essa lógica com cuidado, não copiar um segundo calendário.
- A página **/novenas** contém as datas e os textos das práticas actuais, mas quem entra pela home não vê, no primeiro olhar, que a oração de Santo André está a decorrer nem que a Novena de Natal começa a 16/dez.

**Conclusão do diagnóstico:** o problema não é ausência de conteúdo; é ausência de uma **camada de leitura temporal** entre a identidade do site e o acervo. O site responde bem a “o que existe?” através do menu, da busca e do A–Z; responde mal a “o que é para agora?”.

### 2. Função própria da nova camada

A agenda proposta deve ser uma **lista curta, completa num só olhar e orientada para a acção**. Não deve conter textos longos, imagens nem notícias completas.

Cada linha deve ter apenas:

- uma etiqueta temporal clara — **a decorrer**, **hoje**, **amanhã**, **começa em…**, ou a data/intervalo;
- o nome do acontecimento;
- uma classificação discreta quando ela ajuda — Solenidade, Festa, Novena, Igreja no Brasil;
- um destino único e verificável.

Exemplo de leitura a 5/dez:

| Estado | Item | Destino natural |
|---|---|---|
| A decorrer · até 24/dez | Oração de Santo André | `/novenas#novena-santo-andre` |
| Terça · 8/dez | Imaculada Conceição — Solenidade | cartão de Datas ou conteúdo próprio quando existir |
| Sábado · 12/dez | Nossa Senhora de Guadalupe — Festa | cartão de Datas / peça da véspera quando publicada |
| 12–13/dez | Coleta da Campanha para a Evangelização — CNBB | fonte/conteúdo institucional confirmado |
| Começa quarta · 16/dez | Novena de Natal — até 24/dez | `/novenas#novena-natal` |

A peça editorial da véspera e a festa do dia seguinte **não devem aparecer como dois acontecimentos separados** quando são o mesmo acontecimento visto editorialmente: a agenda anuncia o acontecimento; o link pode mudar da página de preparação para a peça publicada quando ela existir.

### 3. Colocação recomendada face ao carrossel

**Recomendação dos Agentes 5 e 6:** colocar a agenda **dentro do topo, depois do título, do subtítulo e da introdução do hero, e antes da imagem do hero e do carrossel**.

Razões:

- Se ficar apenas “antes do carrossel”, mas depois de toda a imagem do hero, pode continuar fora do primeiro olhar em telemóvel — precisamente a falha relatada pelo proprietário.
- Se ficar **dentro do carrossel**, herda o defeito que se quer corrigir: só um item visível, dependência de setas/pontos e competição com notícias e conteúdos permanentes.
- Se ficar **acima do H1**, enfraquece a identidade da entrada e transforma a agenda na própria marca do site, o que ela não é.
- Depois da introdução, o leitor já sabe onde entrou; a agenda responde logo a seguir: **“e, neste momento, é isto que está a acontecer.”**

Forma recomendada:

- título H2: **“A acontecer — próximos dias”**;
- máximo de **5 itens**;
- sem imagens;
- em ecrã largo, grelha compacta de duas colunas; em telemóvel, lista vertical;
- link final discreto: **“Ver o calendário completo →”**;
- nenhuma animação, nenhuma rotação automática.

O carrossel **não deve ser removido nem substituído**. Os papéis ficam distintos:

- **Agenda:** datas, urgência, participação, orientação imediata.
- **Carrossel:** narrativas, notícias, destaques editoriais e conteúdos permanentes.
- **Calendário:** exploração do mês e do ano.
- **Datas comemorativas:** arquivo anual, explicação das datas e instruções de lembretes.

Para evitar duplicação de função, a agenda deve usar frases curtas e links; o carrossel continua a contar a história. Um mesmo acontecimento pode aparecer nos dois sítios sem contradição, desde que a agenda não copie o texto do slide.

### 4. Como os itens entram e saem

A equipa **não recomenda uma lista estática escrita à mão na home**. Ela resolveria dezembro e criaria um risco permanente de esquecimento. Também não recomenda automação total a partir do calendário, porque o calendário litúrgico, sozinho, não sabe tudo o que a agenda precisa de mostrar.

A solução tecnicamente adequada é **híbrida**:

#### A. Base litúrgica recorrente

Alimentada pelas regras e dados já existentes no site:

- festas e solenidades de data fixa;
- datas móveis calculadas a partir da Páscoa e das regras já codificadas;
- tempos e intervalos litúrgicos quando têm regra anual estável.

Estes itens entram e saem por data, sem edição diária.

**Condição técnica:** a implementação deve reutilizar ou partilhar a lógica/dados do calendário actual. Criar uma segunda tabela completa de festas dentro da home seria repetir, ao nível dos dados, o problema de duplicação já conhecido do site.

#### B. Sobreposição editorial datada

Uma pequena tabela estruturada de agenda, revista por época ou por mês, para aquilo que o calendário geral não contém:

- novenas e práticas com **data de início e de fim**;
- campanhas institucionais anuais;
- acontecimentos da Igreja no Brasil ou do mundo católico com data certa;
- conteúdos sazonais da casa quando têm uma acção concreta associada.

Cada registo deve conter, no mínimo:

- identificador;
- título público;
- tipo (`liturgico`, `devocional`, `campanha`, `casa`);
- início e fim;
- data a partir da qual deve aparecer;
- destino/âncora;
- prioridade;
- fonte;
- ano/ciclo para o qual foi confirmado.

Estes registos não exigem edição diária: são preparados por época. Mas **campanhas não rolam automaticamente para o ano seguinte sem reconfirmação da fonte** — a data de uma coleta anual é um facto institucional desse ano, não uma regra perpétua.

#### C. Regras de exibição propostas

- Janela rolante de **14 dias** para acontecimentos futuros.
- Itens **a decorrer** aparecem durante todo o intervalo.
- Máximo de **5 itens**.
- Ordenação:
  1. o que está a decorrer e pede acção continuada;
  2. o que acontece hoje/amanhã;
  3. por proximidade da data de início;
  4. em igualdade de data, solenidades e festas antes de campanhas ou itens da casa.
- Uma festa pode aparecer até 7 dias antes; uma novena pode ser anunciada alguns dias antes de começar e permanece durante o intervalo; uma campanha pode aparecer até 14 dias antes.
- O item sai automaticamente às 24h do último dia, no fuso local do visitante, em coerência com o comportamento actual do calendário do site.
- Se não houver item elegível, o bloco **esconde-se**, em vez de mostrar enchimento ou uma data velha. O link para o calendário pode permanecer noutro lugar da página.
- Sem JavaScript, deve existir uma saída honesta — por exemplo, uma frase/link para o Calendário e para Datas — porque uma lista calculada por script não pode prometer actualização nesse modo.

### 5. Relação com a fila estrutural

Esta proposta pertence à **família da Opção A — descoberta e orientação na entrada**, não à Opção B nem à reestruturação em URLs.

Classificação proposta:

- **Novo item 2.4 da fila consolidada, no grupo DESCOBERTA:** “Camada temporal de entrada — A acontecer / Próximos dias”.
- É uma extensão natural da Opção A já executada: essa opção tornou as páginas encontáveis e partilháveis a partir de fora; esta torna o **tempo presente** encontável logo depois de entrar.
- **Não é Opção B:** não declara hierarquia entre Partes, Curso e menu; não reordena secções; não funde verbetes; não altera o modelo de conteúdo.
- **Não é Fase 2:** não reequilibra nem reescreve conteúdo existente.
- **Não é Opção C/Fase 4:** não cria URLs novas nem transforma a home em portal de tópicos.
- **Não exige esperar pela decisão-mãe 1.1**, desde que a versão 1 seja limitada à home e apenas ligue para destinos existentes. A agenda não deve, nesta fase, ser replicada pelas páginas satélite nem transformar-se num sistema global partilhado por todo o site; essa expansão, se um dia for desejada, já tocaria na governação da fonte única.
- Também **não decide o item 5.1** (o livro à entrada). Colocar uma agenda breve no hero melhora a prioridade prática do serviço ao leitor, mas não move nem julga o bloco do livro; essa continua a ser uma decisão de identidade separada.

### 6. Custo e manutenção estimados

Sem custo monetário externo. Estimativa de trabalho, a confirmar no pacote de execução:

- **Versão híbrida recomendada:** cerca de **2–4 dias de trabalho repartidos** — lógica/dados e integração, desenho responsivo e acessibilidade, validação editorial das datas e testes com relógio simulado em várias datas.
- O intervalo é largo por uma razão concreta: a lógica do calendário actual está encapsulada na secção do calendário. Partilhá-la sem duplicar dados é a parte que precisa de desenho técnico; a parte visual, isolada, é pequena.
- **Manutenção ordinária:** cerca de **20–30 minutos por mês** para rever os próximos 45–60 dias, confirmar destinos e preparar a sobreposição editorial.
- **Revisões de época:** cerca de **1–2 horas** antes de Advento/Natal, Quaresma/Semana Santa/Páscoa e outras épocas fortes, incluindo a confirmação anual de campanhas.
- **Sem edição diária** no funcionamento normal: entrar, sair e ordenar são calculados a partir das datas.

Critérios mínimos de aceitação, se o proprietário aprovar uma execução futura:

1. A 5/dez/2026, a agenda mostra os cinco itens do exemplo, com rótulos e destinos correctos.
2. A 9/dez, a Imaculada já saiu; a 17/dez, a Novena de Natal aparece como “a decorrer”; a 25/dez, os itens de dezembro já saíram.
3. Nenhuma festa/campanha aparece depois do seu fim por falta de remoção manual.
4. Não é criada uma segunda cópia integral do calendário litúrgico.
5. Em telemóvel, os itens são legíveis sem carrossel, sem imagens e sem deslocamento horizontal.
6. Todos os destinos resolvem para páginas/âncoras existentes; um destino ainda não publicado não é ligado.
7. O bloco vazio não mostra datas velhas nem texto promocional de substituição.

## VIABILIDADE

**Viável com condições.**

É viável no site estático actual, com JavaScript e dados estruturados locais, sem servidor novo, sem base de dados e sem custo recorrente. As condições são:

1. modelo híbrido — calendário para o recorrente, sobreposição editorial para intervalos e campanhas;
2. reutilização/partilha da lógica do calendário, sem duplicar a tabela inteira;
3. âmbito limitado à home na versão 1;
4. confirmação editorial de cada campanha e de cada destino;
5. regras automáticas de entrada, ordenação e saída testadas em datas simuladas.

Uma versão alimentada **só** pelo calendário é viável tecnicamente, mas não cumpre a proposta: deixaria de fora precisamente dois dos exemplos centrais do proprietário — a Novena de Santo André como prática em curso e a coleta da CNBB.

Uma versão **só** editorial e estática também é viável, mas não é recomendada como solução permanente: depende de alguém se lembrar de a actualizar e pode mostrar como actual uma data já passada — uma falha de confiança maior do que não ter agenda.

## BENEFÍCIOS

- **Resposta imediata à pergunta “o que é para agora?”** — o leitor encontra, sem abrir o carrossel nem descer até ao calendário, aquilo que está a decorrer ou prestes a começar.
- **Mais participação nas práticas sazonais:** novenas têm janela curta; uma novena excelente que só é descoberta no dia 20 tem menos valor prático do que a mesma novena anunciada no início e acompanhada durante o percurso.
- **Melhor uso do acervo existente:** a casa já pagou o custo de escrever as novenas, as datas e o calendário; a agenda aumenta o rendimento desse trabalho sem exigir uma vaga de conteúdo novo.
- **Menos dependência do carrossel:** acontecimentos com data deixam de competir, slide a slide, com livros, cursos e notícias sem prazo.
- **Ritmo de regresso:** uma entrada que muda com o ano litúrgico dá ao leitor recorrente uma razão simples para voltar — não por novidade artificial, mas porque a vida da Igreja tem estações.
- **Baixo peso técnico:** texto e datas apenas; não acrescenta imagens ao ficheiro da home nem agrava materialmente o problema dos 25 MB.
- **Separação editorial saudável:** a agenda resume e encaminha; não duplica artigos, não cria uma segunda camada de notícias e não altera a substância do site.

## RISCOS E DESVANTAGENS

- **Data errada ou velha é pior do que ausência de agenda.** Uma coleta com o fim de semana errado ou uma novena anunciada depois de terminar prejudica a confiança. Mitigação: fonte por registo, expiração automática e confirmação anual das campanhas.
- **Ambiguidade de calendários e transferências locais.** O site serve leitores ligados ao Brasil e ao Canadá; certas celebrações podem ser transferidas localmente. A agenda deve anunciar a data do calendário que declara usar e não prometer horários nem práticas paroquiais locais.
- **Ruído no topo.** Se entrarem memórias menores, notícias sem acção e todos os domingos indiferenciados, o bloco vira outra lista genérica. Mitigação: janela de 14 dias, máximo de 5 itens e critérios de relevância/acção.
- **Duplicação funcional com o carrossel e com “Próxima data”.** Sem papéis definidos, o mesmo acontecimento pode aparecer três vezes com palavras diferentes. Mitigação: agenda = índice temporal; carrossel = narrativa; Datas = arquivo anual. Na execução, deve decidir-se se o aviso “Próxima data” fica como está ou passa a remeter para a agenda, sem o remover silenciosamente.
- **Duplicação técnica de dados.** A tentação de copiar as festas para um segundo script é real. Mitigação: critério de aceitação expresso — partilhar a fonte/lógica do calendário ou justificar tecnicamente qualquer excepção.
- **Dependência de JavaScript para o cálculo.** O site já usa esse padrão no calendário e no santo do dia, mas a agenda deve ter comportamento honesto sem JavaScript e não apresentar uma fotografia velha como se fosse cálculo actual.
- **A agenda não resolve a descoberta externa.** Quem ainda não conhece o site continua dependente de pesquisa, partilhas e links. O ganho principal é orientação, retenção e participação de quem já entrou.
- **Trabalho editorial pequeno, mas permanente.** “Sem edição diária” não significa “sem dono”: alguém tem de rever a sobreposição por época e confirmar campanhas. Esse custo está estimado e deve ser assumido no ciclo mensal da equipa.

## ALTERNATIVAS

### Alternativa A — Lista editorial estática de dezembro

Escrever directamente na home os cinco itens actuais, com links, e removê-los/substituí-los manualmente nas próximas épocas.

- **Custo:** cerca de meio dia a 1 dia.
- **Vantagem:** é a forma mais rápida de corrigir a falha neste Advento.
- **Desvantagem:** nasce com data para falhar; cada novena, festa ou campanha exige nova intervenção; o risco de uma data velha ficar na entrada é alto.
- **Juízo:** aceitável apenas como remendo temporário e explicitamente datado, não como arquitectura.

### Alternativa B — Agenda híbrida estruturada **(recomendada)**

Bloco compacto no topo; base litúrgica recorrente reutilizada do calendário; sobreposição editorial datada para novenas, campanhas e acontecimentos confirmados; entrada, ordenação e saída automáticas.

- **Custo:** cerca de 2–4 dias de trabalho repartidos; manutenção mensal breve.
- **Vantagem:** cumpre todos os exemplos do proprietário e continua correcta sem edição diária.
- **Desvantagem:** exige algum desenho técnico para não duplicar o calendário e uma rotina mensal de confirmação.
- **Juízo:** melhor equilíbrio entre rapidez, confiança e manutenção.

### Alternativa C — Agenda alimentada só pelo calendário litúrgico

Gerar a lista exclusivamente das festas fixas e móveis já codificadas.

- **Custo:** cerca de 1–2 dias, conforme o trabalho de partilha da lógica.
- **Vantagem:** manutenção mínima e recorrência anual limpa.
- **Desvantagem:** não representa intervalos devocionais, novenas futuras, campanhas da CNBB nem acontecimentos editoriais datados; resolve só metade do problema observado.
- **Juízo:** tecnicamente arrumada, editorialmente insuficiente.

### Alternativa D — Adiar para a Opção B ou para a reestruturação

Não criar a agenda agora e tratá-la apenas quando a organização geral do site for redesenhada.

- **Custo imediato:** zero.
- **Vantagem:** evita qualquer trabalho que uma futura arquitectura possa absorver.
- **Desvantagem:** deixa sem resposta uma falha simples e actual de orientação; perde a janela do Advento/Natal; mistura um problema de descoberta temporal com decisões estruturais muito maiores que ele não depende.
- **Juízo:** não recomendada.

## RECOMENDAÇÃO DA EQUIPE

A equipa recomenda a **Alternativa B — agenda híbrida estruturada**, classificada como **item 2.4 de DESCOBERTA**, na família da Opção A.

Especificação recomendada para a decisão do proprietário:

- título **“A acontecer — próximos dias”**;
- colocação **após a introdução do hero e antes da imagem do hero e do carrossel**;
- janela de **14 dias**, máximo de **5 itens**, sem imagens e sem rotação;
- base litúrgica reutilizada do calendário existente;
- sobreposição editorial datada para novenas, campanhas e acontecimentos confirmados por fonte;
- saída automática no fim de cada item;
- âmbito da versão 1 limitado à **home**, com links para destinos já existentes;
- nenhuma replicação pelas satélites nesta fase;
- manutenção mensal da equipa, sem edição diária.

A equipa recomenda ainda que a aprovação, se for dada, identifique expressamente se autoriza apenas a preparação do pacote de execução ou a execução da versão 1 neste âmbito. A distinção importa: este parecer, por si só, não autoriza código.

## DECISÃO PENDENTE

Do proprietário:

1. **Escolher a alternativa:** A (remendo estático), B (híbrida — recomendada), C (só calendário) ou D (adiar para a estrutura).
2. Se escolher **B**, confirmar o âmbito recomendado: colocação no topo, janela de 14 dias, máximo de 5 itens, versão 1 só na home.
3. Dizer se a palavra dele autoriza **só preparar o pacote de execução** ou **executar a versão 1** nesse âmbito, com revisão editorial e verificação em datas simuladas antes de a dar por concluída.

**Nada foi implementado. Esta avaliação não é autorização.**

— Diretor-Geral (Agente 0), Equipa A Linha da Fé · 5/dez/2026
