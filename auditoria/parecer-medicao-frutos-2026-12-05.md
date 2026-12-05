# PARECER — Medição e visualização dos frutos do site (visitas, funil do Curso, sinais de perseverança)
## Equipa Permanente A Linha da Fé · Etapa A (avaliação) · 5 de dezembro de 2026
### Ideia do proprietário (~11:28): «Se o nosso trabalho não for capaz de converter as almas para Cristo, estamos falhando. Podemos criar meios de visualizar isso — contador de visitas, quantas pessoas iniciaram o curso de catequese, quantas concluíram, etc.? Coloca para a equipe avaliar.»

> **DECISÃO DO PROPRIETÁRIO (5/dez/2026, ~11:36): Alternativa C APROVADA** — medir por dentro, nada público. Contador público de visitas: **NÃO** (decidido). Testemunho público sazonal: decisão separada futura, **não** aprovada. Execução registada em `registo-decisoes.md` (entrada de 5/dez/2026 — Alternativa C); atos dele preparados em `actos-proprietario-medicao-2026-12-05.md`; desenho da Fase 3 em `desenho-sinais-funil-fase3-2026-12-05.md`.

---

## PROPOSTA
Criar meios de **visualizar o fruto visível** do trabalho do site: (a) quantas pessoas chegam (visitas, origem, páginas); (b) quantas **começam** o Curso de Catequese («O Caminho», 43 lições em 8 módulos), como avançam módulo a módulo e quantas **concluem**; (c) outros sinais já presentes na casa — novenas abertas e rezadas, uso do roteiro do Terço, progresso da leitura do Novo Testamento, cliques da agenda «A acontecer», regressos ao site. E decidir **onde** esses números vivem: painel interno da equipa/proprietário, ou também exibição pública no site.

## ESPECIALISTAS CONSULTADOS
- **04 — Editor-Chefe e Revisor Científico** (moldura teológica e linguagem da casa sobre números)
- **06 — Arquiteto Digital, Web e SEO** (viabilidade técnica, ferramentas, privacidade, arquitetura estática)
- **05 — Designer de Experiência** (onde os números aparecem; leitura pública vs. interna)
- **07 — Marketing e Estratégia de Conteúdo** e **08 — Crescimento e Aquisição** (o que medir para servir a missão; métricas de vaidade vs. métricas de fruto)
- **00 — Diretor-Geral** (consolidação, classificação por níveis, sequenciamento com a migração de fonte única)

## PARECER TÉCNICO

### 0. Estado atual (verificado no código, 5/dez/2026)
- **O site não mede nada.** Não há qualquer ferramenta de analítica instalada (nenhum script externo de medição em `index.html`; os únicos dados de uso que existem são os registos do servidor Vercel, que ninguém lê de forma estruturada).
- O **Curso («O Caminho»)** guarda o progresso **só no aparelho do leitor** (`localStorage`, chave `linhaDaFe.caminho.v1`): 43 lições, cada uma marcada «concluída» pelo próprio leitor, com data. Não há contas, não há servidor, **ninguém fora daquele aparelho sabe que o curso foi começado ou concluído**. O mesmo desenho vale para o contador de leitura do NT (260 capítulos).
- A carta da equipa (Agentes 7 e 8) já nomeia indicadores — *visitantes e leitores recorrentes; tempo de leitura; páginas mais visitadas; pesquisas no Google; partilhas* — que hoje **não são medidos por instrumento nenhum**. Na prática, a equipa está a cumprir uma cadência de crescimento às cegas.

### 1. A moldura honesta (voz do Agente 04 — governa todo o resto)
**A conversão não se conta.** Converter almas é obra da graça; nenhum contador mede graça, e a casa não pode falar como se medisse. A Escritura é direta nos dois sentidos:
- A favor de prestar contas do trabalho: a parábola dos talentos (Mt 25) — o servo presta contas do que fez com o que recebeu. Medir é **mordomia**: saber onde as pessoas chegam, onde param e onde desistem, para servir melhor.
- Contra contar como glória: o censo de David (2 Sm 24) — contar o povo como quem conta força própria foi pecado. E o critério do fruto é de Cristo: «pelos seus frutos os conhecereis» (Mt 7,16) — frutos, não tráfego.
- A fórmula de trabalho da casa, proposta pelo 04: **«Eu plantei, Apolo regou, mas Deus é que deu o crescimento» (1 Cor 3,6).** Nós contamos o plantar e o regar — passos dados, lições perseveradas, novenas rezadas. O crescimento é de Deus e não entra em tabela nenhuma.
**Consequência prática para a linguagem:** o painel interno chama-se **«Sinais do caminho»**, nunca «conversões». Toda a exibição de números, interna ou pública, carrega a nota fixa: *«Contamos passos, não conversões. Estes números dizem onde as pessoas chegam, onde param e onde perseveram — para servirmos melhor.»*

### 2. O que vale medir (07 + 08) — fruto vs. vaidade
**Métricas de vaidade (não governam nada; no máximo, contexto):** total bruto de pageviews; «hits»; contadores cumulativos desde a fundação; seguidores como fim.
**Sinais de fruto visível (o painel proposto):**
1. **Chegada:** visitantes únicos e sessões por semana; origem (pesquisa Google, direto, partilhas, redes); páginas de entrada.
2. **Funil do Curso (o coração do pedido):** começaram (primeira lição marcada) → conclusão por módulo (8 marcos) → **concluíram as 43**. A curva de abandono por módulo é o dado mais útil de todos: diz onde a formação perde as pessoas, e é aí que a equipa deve trabalhar.
3. **Perseverança e regresso:** leitores que voltam em semanas diferentes; progresso da leitura do NT; selos «Atualizado — vale revisar» que trazem o aluno de volta.
4. **Vida de oração servida:** aberturas das novenas (e, na época, quantos aparelhos acompanham a novena dia após dia); uso do roteiro do Terço; cliques da agenda «A acontecer» para as páginas de festa/novena.
5. **Fruto qualitativo (não é número, mas regista-se):** mensagens recebidas pelo formulário de contato — testemunhos, pedidos, dúvidas de fé. Um testemunho vale mais que mil pageviews; o relatório semanal deve citá-los (sem nomes) quando existirem.

### 3. Como medir — visitas (06)
Site estático no Vercel, sem base de dados, com uma única função serverless (`api/contato.js`). Opções comparadas:
| Opção | Custo | Privacidade | Encaixe |
|---|---|---|---|
| **Vercel Web Analytics** | Grátis no plano atual, com teto de eventos/mês; acima do teto, plano pago | Sem cookies, sem dados pessoais, sem banner de consentimento | Nativo da plataforma onde o site já vive; um script, reversível |
| **Google Search Console** | Grátis | Conta Google do proprietário; mede pesquisas/cliques no Google, não o site | Complementa: diz *o que as pessoas procuram* quando nos encontram |
| Google Analytics 4 | Grátis | Cookies, consentimento, perfilha utilizadores — **rejeitado** pela postura da casa | Desproporcionado e contrário à confiança do leitor |
| Plausible (nuvem) | Pago (~US$ 9/mês) | Excelente (sem cookies) | Bom produto, mas é **gasto + conta externa** sem vantagem decisiva nesta escala |
| Umami / GoatCounter | Software grátis; nuvem com plano grátis limitado ou auto-hospedado | Sem cookies | Auto-hospedar exige servidor/base de dados que a casa não tem; conta externa na nuvem |
| Contador feito à mão (função serverless + armazenamento) | Grátis em teoria | Desenhável sem cookies | Exige provisionar armazenamento (ato na conta do proprietário) e **reinventa pior** o que o Vercel já dá: contagens brutas infladas por robôs, sem noção de visitante |

### 4. Como medir — o funil do Curso (06, com honestidade do 04)
Sem contas, «começou» e «concluiu» só podem significar, com verdade: **aparelhos/navegadores** que marcaram a primeira lição e aparelhos que marcaram as 43 — auto-declarado, como hoje. A mesma pessoa no telemóvel e no computador conta duas vezes; quem limpa o navegador «recomeça». Dito isto, o sinal é real e útil: ordens de grandeza e, sobretudo, a **forma da curva** de abandono.
- **Desenho proposto:** o código do Curso passa a emitir, além de gravar localmente, um **sinal anônimo e agregado** em três momentos apenas — primeira lição concluída, cada módulo fechado, curso concluído — para um endpoint próprio mínimo (ou para o sistema de eventos da ferramenta de visitas, se a escolhida o suportar). Sem cookies, sem impressão digital, sem identificar ninguém: só contadores somados por dia. É código da casa, testável e reversível.
- **Sequenciamento obrigatório:** o script do Caminho existe hoje **duplicado** dentro de `index.html` (a duplicação conhecida da casa). Instrumentar agora é fazer o trabalho duas vezes e colidir com a migração de fonte única (item 1.1, em execução). O funil entra **depois da fase piloto da migração**, sobre a fonte única — desenho já, código na sua vez.

### 5. Onde os números vivem (05 + 06)
- **Painel interno — SIM, é o destino principal.** Os números entram no **relatório semanal** que o Diretor-Geral já envia (a carta prevê «relatório semanal com indicadores» — hoje esse relatório não tem indicadores porque não há instrumentos). Nada de novo para o proprietário aprender: os sinais chegam dentro do relatório que já existe.
- **Contador público de visitas — NÃO.** O contador de visitas visível é um idioma dos anos 90 (GeoCities); numa casa que pede para ser levada a sério como formação católica, ele **data o site, convida à vaidade e mede a métrica mais fraca de todas**. 05 e 06 concordam: não propor.
- **Testemunho público de frutos — TALVEZ, noutra forma e só por decisão dele.** Diferente do contador é uma frase discreta e sazonal, de ação de graças e não de vaidade — ex.: durante a Novena de Natal, «esta novena está a ser rezada connosco em N aparelhos». É testemunho comunitário, não placar. Mesmo assim: **exibir números ao público toca a identidade e a reputação da casa → decisão do proprietário**, com texto revisto pelo 04, número verdadeiro e modesto, e nunca em permanência na página principal.

### 6. Classificação por níveis (regime de autonomia)
| Peça | Nível | Porquê |
|---|---|---|
| Adicionar o script do Vercel Web Analytics ao site | **Nível 2** (código, testado, reversível) | Mas a **ativação** no painel do Vercel é um clique **na conta do proprietário** — ato dele, de 1 minuto, quando ele quiser |
| Google Search Console | **Proprietário** | Criar/verificar propriedade é conta externa em nome dele |
| Plausible ou qualquer ferramenta paga | **Nível 3** | Gasto + compromisso externo — fora do orçamento autorizado (nenhum) |
| Sinais anônimos do funil (código do Curso + endpoint) | **Nível 2** | Código da casa, sem dados pessoais, reversível; entra pós-migração |
| Painel interno no relatório semanal | **Nível 1** | Organização/reporte interno |
| **Qualquer exibição pública de números** | **Proprietário** | Identidade/apresentação pública da casa |

## VIABILIDADE
Alta e barata. A peça de visitas é um script + um clique do proprietário; a de pesquisas é uma verificação de conta dele; a do funil é 2–4 dias de trabalho do Agente 06 **depois** da migração de fonte única, sem custo recorrente. Nenhuma peça exige base de dados, contas de leitores ou mudança de arquitetura. A única dependência real é o sequenciamento com o item 1.1.

## BENEFÍCIOS
1. A equipa deixa de trabalhar às cegas: os indicadores que a carta já manda reportar passam a existir.
2. O funil do Curso mostra **onde a formação perde as pessoas** — o dado mais acionável do site inteiro (um módulo onde todos param é um módulo a rever, não um público a culpar).
3. As épocas (novenas, Advento, Quaresma) passam a ser avaliadas por perseverança real, não por impressão.
4. Presta contas ao proprietário na forma certa: mordomia do trabalho, com a moldura teológica explícita — números a servir a missão, nunca a substituí-la.

## RISCOS E DESVANTAGENS
1. **Vaidade institucional** — o risco maior não é técnico: é a casa começar a otimizar para o número (títulos para clique, conteúdo para tráfego) e a tratar alcance como conversão. Mitigação: a moldura do §1 escrita no painel e na carta; o 04 vigia a linguagem de todos os relatórios.
2. **Números pequenos lidos como fracasso** — um site jovem terá contagens modestas; lidas sem a moldura, desanimam. O relatório semanal apresenta tendências e a curva do funil, não placares absolutos em destaque.
3. **Precisão limitada do funil** — aparelhos ≠ pessoas; auto-declarado. Mitigado pela nomenclatura honesta («aparelhos que começaram», «percursos concluídos»).
4. **Privacidade** — qualquer ferramenta futura que peça cookies ou perfilhação reabre esta avaliação; o desenho atual é deliberadamente sem cookies e sem dados pessoais.
5. **Teto gratuito do Vercel Analytics** — se o tráfego crescer além do teto de eventos, os dados param ou pedem plano pago; isso seria, nessa altura, um problema bom e uma decisão nova (Nível 3), não uma urgência.

## ALTERNATIVAS
- **A — Não medir nada (status quo).** Rejeitada: a carta já exige indicadores aos Agentes 7/8; sem instrumentos, o crescimento é opinião.
- **B — Só visitas (Vercel Web Analytics).** Resolve a chegada, ignora o pedido central (o funil do Curso).
- **C — Visitas + pesquisas + funil, tudo interno, custo zero (RECOMENDADA).** Vercel Web Analytics (script N2 + clique de ativação dele) → Search Console (conta dele) → sinais anônimos do funil pós-migração → painel «Sinais do caminho» dentro do relatório semanal. Sem exibição pública.
- **D — Ferramenta externa dedicada (Plausible/Umami/GoatCounter).** Viável e respeitadora da privacidade, mas paga ou exige conta/infraestrutura, sem vantagem decisiva sobre C nesta escala. Fica como caminho futuro se C se mostrar curto.
- **E — Contadores públicos no site.** Rejeitada na forma de contador de visitas (vaidade, era errada, métrica fraca). Sobrevive apenas a variante estreita do §5 — testemunho sazonal de frutos — e só por decisão expressa do proprietário.

## RECOMENDAÇÃO DA EQUIPE
**Alternativa C, em três fases, sem gasto e sem nada público:**
1. **Fase 1 (já, Nível 2 + 1 clique dele):** Vercel Web Analytics no site; ativação no painel Vercel pelo proprietário quando passar pelo computador.
2. **Fase 2 (conta dele):** Google Search Console verificado — as pesquisas que trazem as pessoas passam a constar do relatório semanal.
3. **Fase 3 (pós-migração de fonte única):** sinais anônimos do funil do Curso (começaram / por módulo / concluíram) e dos demais sinais (novenas, Terço, leitura do NT, agenda), consolidados no painel interno **«Sinais do caminho»** do relatório semanal, com a nota fixa do Agente 04: *contamos passos, não conversões*.
E a moldura do §1 — a frase de 1 Cor 3,6 e a nota de linguagem — escrita na carta da equipa, para governar todos os relatórios futuros.

## DECISÃO PENDENTE
Do proprietário:
1. **Aprovar a Alternativa C** (ou escolher outra) — a aprovação cobre as Fases 1 e 3 como trabalho da equipa nos Níveis 1–2; as Fases 1 e 2 incluem os dois atos curtos na conta dele (ativar o Analytics no Vercel; verificar o Search Console), que a equipa prepara e acompanha, mas não executa por ele.
2. **Exibição pública:** a recomendação é **não**; se um dia quiser o testemunho sazonal de frutos (§5), é decisão separada, com texto do 04.
Nada se implementa a partir deste parecer sem a palavra dele sobre o ponto 1.

---
*Registado na fila consolidada como item **4.6** e no diário da equipa (5/dez/2026). Nenhuma implementação feita nesta corrida — Etapa A apenas.*
