# PARECER §8 — AVALIAÇÃO DA ESTRUTURA DO SITE: ORGANIZAÇÃO DOS TÓPICOS, COERÊNCIA COM A PROPOSTA E ENTREGA AO LEITOR
## Equipa A Linha da Fé · Etapa A (avaliação apenas — nenhuma alteração ao site)
### Diretor-Geral (Agente 0), com os Agentes 6 (Arquitectura/Web/SEO), 5 (Experiência do Leitor), 4 (Editor-Chefe) e 1/2/3 (cobertura temática)

**Data:** 4 de dezembro de 2026 · **Origem:** pedido directo do proprietário — *"eu gostaria de saber se é possível a equipa da Linha da Fé fazer uma avaliação da estrutura do site, sobre a organização dos tópicos, se está fazendo sentido e se entrega o que o site propõe."*

**Método:** leitura programática integral do site real como está hoje no repositório-fonte e verificação ao vivo em produção (medições de 4/dez/2026, depois da Fase 0 e do item 3 executados). Este parecer **constrói sobre a Missão 1** (`relatorio-auditoria-inicial-2026-12-04.md`) e actualiza-a onde o site entretanto evoluiu ou onde a medição de hoje é mais fina: a Missão 1 descreveu a home como uma página única e rolável; hoje o site corre em **modo de páginas por JavaScript** (só a secção activa é visível; sem JavaScript, volta a ser página única), tem **menu de topo completo**, **busca geral** e **índice A–Z** — a descoberta *dentro* do site é melhor do que a Missão 1 registou. A descoberta *a partir de fora* (motores de busca) mantém o diagnóstico da Missão 1.

---

## PROPOSTA DO PROPRIETÁRIO

Não é uma proposta de obra: é um pedido de avaliação. As três perguntas dele, na ordem dele:

1. **Organização dos tópicos** — a organização actual dos tópicos/secções faz sentido?
2. **Coerência** — a estrutura corresponde ao que o site se propõe ser?
3. **Entrega** — o leitor consegue de facto chegar ao que o site oferece e usá-lo?

## ESPECIALISTAS CONSULTADOS

- **6 — Arquiteto Digital/Web/SEO:** arquitectura da informação, URLs, descoberta interna e externa.
- **5 — Experiência do Leitor:** navegação, encontrabilidade, percursos de leitura.
- **4 — Editor-Chefe:** coerência editorial da organização (sistemas de classificação, duplicações, hierarquia).
- **1/2/3 — Cobertura temática:** o peso real de cada área face à espinha declarada e às lacunas da Missão 1.
- **0 — Diretor-Geral:** consolidação e veredictos.

## O QUE O SITE É HOJE (factos medidos, 4/dez/2026)

- **6 URLs públicas** (sitemap): a home + 5 satélites (`/novenas`, `/linha-do-tempo`, `/d-sebastiao`, `/escravidao`, `/jesuitas-brasil`).
- **A home concentra 108 secções** num ficheiro de **25.050.945 bytes** (91% imagens em base64 — medição da Missão 1, tamanho confirmado idêntico hoje).
- **Três sistemas de organização coexistem:**
  1. **As três Partes** (a espinha declarada no hero: Origens → Fundamento → Defensores): contentores reais — Parte I com 14 verbetes (Adão a João Batista), Parte II com apenas **4** (Jesus; Maria e São José; Apóstolos; Sucessão Apostólica), Parte III com 11 heróis.
  2. **O Curso (O Caminho):** 43 lições em 8 módulos, cuja ordem é mantida por uma cadeia de navegação lição a lição; as lições *são* os verbetes/secções (o próprio site declara em `#portas`: "dois modos, e um só conteúdo").
  3. **As categorias do menu:** 10 grupos por tarefa/tema (Comece aqui · Vida prática · Sacramentos · Novenas · A Linha · Os Verbetes · Temas e Doutrina · Escatologia · Perguntas frequentes · Os Papas) — é o sistema que o leitor efectivamente usa.
- **A ordem física do documento não corresponde a nenhum dos três sistemas:** as Partes estão nas posições 40, 41 e 89 da sequência; entre elas, 59 secções autónomas alternam de categoria **39 vezes** (Fundamentos ×44 secções, Aprofundamento ×25, História ×13, Vida prática ×10, Dúvidas ×8); os módulos 7–8 do Curso (lições 37–43) vivem fisicamente nas posições 100–106, **depois** da secção Fontes (99).
- **Duplicação hub × satélites medida hoje (shingles de 12 palavras): 98,3%–99,1%** do texto de cada satélite está verbatim dentro da home. Mantém-se o P1 da Missão 1; a Fase 0 e o item 3 foram corrigidos **nas duas cópias em sincronia** (o item 3, em oito loci) — o custo permanente do modelo já não é hipótese, é prática registada.
- **Descoberta interna (funciona):** menu completo; busca geral com **236 entradas** indexadas (tópicos, lições, perguntas); índice A–Z; modo de páginas com título próprio por tópico e endereço partilhável por âncora (`linhadafe.com/#trindade`); progresso do Curso guardado no aparelho.
- **Descoberta externa (não funciona):** a home **continua sem meta description, sem canonical, sem Open Graph e sem JSON-LD** (verificado hoje); `robots.txt` devolve **404** ao vivo; `favicon.ico` devolve **404** (já diagnosticado; correcção atribuída à sessão de segunda-feira do Agente 6, por decisão do proprietário); os 108 tópicos disputam **uma só URL** perante o Google — o sitemap declara 6 URLs ao todo.
- **Satélites:** leves (~108–124 KB), **com meta description** (melhores que a home neste ponto), mas **sem H1 e sem menu**: ligam entre si (circuito fechado das 4 páginas de história) e para a home por URL absoluta; nenhum caminho de uma satélite para os tópicos do hub. E todos os links da home para "novenas", "linha do tempo" etc. apontam para as **âncoras das cópias embutidas** (`#novenas`, `#linha-do-tempo`), nunca para as páginas satélite — a página `/novenas` existe para quem chega de fora; quem está dentro nunca a visita.

## PARECER TÉCNICO

### Pergunta 1 — A organização dos tópicos faz sentido? (Agentes 6, 5, 4)

**Faz sentido para quem consulta; não faz sentido para quem lê em sequência — e o site promete as duas coisas.**

- **A favor:** a organização *visível* ao leitor (menu por tarefas e temas) é coerente, cobre o acervo inteiro e fala a língua do leitor ("Comece aqui", "Viver a fé", "Perguntas frequentes"). A busca e o A–Z completam-na. Em modo de páginas, cada tópico abre isolado, com título próprio — a experiência de consulta é a de um site de muitas páginas.
- **Contra:** a organização *real* do documento é **acrescentada, não desenhada**: cresceu por apêndice (os módulos finais do Curso depois das Fontes; as Partes separadas por 48 secções estranhas a elas; pares quase duplicados — `santos`/`santos-guia`, `concilios`/`concilios-guia` — apresentados no menu como duas portas para o mesmo tema, sem indicar qual é a canónica). Quem lê "de uma vez" (promessa do hero) segue uma ordem que não é a das Partes, nem a do Curso, nem a das categorias. Sem JavaScript, o fallback é essa mesma ordem, em 25 MB.
- **A Parte II é o sintoma mais claro:** chama-se "O Fundamento", é o centro da espinha declarada — e contém 4 verbetes, enquanto 44 secções etiquetadas "Fundamentos" vivem fora dela. A espinha existe, mas não carrega o peso que o nome promete.

### Pergunta 2 — A estrutura corresponde ao que o site se propõe ser? (Agentes 4, 1, 2, 3)

**A proposta do site, nas suas próprias palavras** (hero e `#portas`): contar "a linha que atravessa dois mil anos" — *as origens, o fundamento, e os homens e momentos que a defenderam* — como "guia de consulta rápida", "para ler de uma vez ou consultar em segundos", em dois modos (seguir o Curso ou consultar livremente) sobre um só conteúdo.

- **Onde a estrutura serve a proposta:** as três Partes espelham literalmente o arco do hero; o modo de consulta cumpre "consultar em segundos" (busca, A–Z, páginas isoladas); o modo Curso cumpre o percurso guiado, com progresso guardado; a declaração "dois modos, um só conteúdo" é honesta e está implementada.
- **Onde a estrutura trai a proposta:**
  1. **A vista inicial abre com a promoção de um livro** (`#o-barqueiro` é o primeiro bloco da página inicial, antes dos destaques e das portas) — o primeiro conteúdo que o visitante vê não é a Linha: é um anúncio. Num site cuja proposta é a própria Linha, a ordem da entrada diz o contrário.
  2. **O título promete heróis; o acervo entrega um catecismo com um capítulo de heróis.** "Heróis do Cristianismo" é o nome do site; os heróis são 11 verbetes dentro da Parte III, numa obra cuja massa é catequese, apologética e vida prática (44 secções "Fundamentos" + 25 "Aprofundamento"). Não é um defeito de conteúdo — é uma tensão entre a promessa da porta e a casa real.
  3. **A "linha" tem elos em falta** (Missão 1, §4, ainda abertos): Jeremias e Ezequiel ausentes (a Parte I salta de Isaías para Daniel); Cruzadas e Reforma sem narrativa própria; formação de Portugal e expansão marítima ausentes — a linha que "chega ao Brasil" tem o salto 1415–1500 por contar. Uma linha com elos em falta é, estruturalmente, o contrário da proposta.
  4. **A devoção está partida em dois ficheiros:** a home tem a sua `#novenas` (São José) e a página `/novenas` junta-lhe o `#advento` — o crescimento devocional acontece em dois sítios, reflexo da duplicação (P1).

### Pergunta 3 — O leitor consegue chegar ao que o site oferece? (Agentes 6, 5)

- **Quem já chegou, sim:** menu, busca (236 entradas), A–Z, âncoras partilháveis, Curso com progresso — a entrega interna é real e melhor do que a Missão 1 registou.
- **Quem ainda não chegou, quase não:** para o Google, o site são 6 URLs; 108 tópicos competem dentro de uma página sem descrição nem dados estruturados; `robots.txt` em 404; a página de entrada pesa 25 MB (~15–20 s em 4G típico antes de renderizar, medição da Missão 1) — a porta principal é a página mais pesada do site, para um público muito dele em telemóvel.
- **Quem entra por uma satélite fica num circuito fechado:** sem menu e sem H1, com links apenas para as outras páginas de história e para a home — o resto do acervo (Curso, sacramentos, novenas) é invisível a partir dali.
- **O precedente `/novenas`, actualizado:** já não é órfã no sitemap nem no menu — mas continua órfã *funcional*: nenhum link interno aponta para a página; todos apontam para a cópia embutida. É a duplicação em miniatura.

## VIABILIDADE

Avaliação apenas — viabilidade das propostas na secção própria. Nenhuma reestruturação é viável "por arrasto": qualquer mexida na ordem ou nos contentores exige antes a decisão de governação pendente desde a Missão 1 (fonte única de verdade), sob pena de corrigir/ordenar duas vezes.

## BENEFÍCIOS (do estado actual, a preservar em qualquer opção)

- Menu por tarefas/temas completo e em linguagem do leitor; busca e A–Z eficazes; modo de páginas com título por tópico.
- O modelo "dois modos, um só conteúdo" (Curso × consulta sobre os mesmos textos) — económico e pedagogicamente sensato.
- Satélites leves e rápidas, com meta description — a arquitectura leve já existe dentro do próprio site.
- Integridade de âncoras (0 quebradas, Missão 1) mantida pela disciplina de ids.

## RISCOS E DESVANTAGENS (problemas estruturais, priorizados)

| # | Gravidade | Problema |
|---|---|---|
| E1 | **CRÍTICO** | Duplicação hub × satélites de 98,3–99,1% (medida hoje): cada correcção faz-se duas vezes (provado na Fase 0/item 3); o risco de divergência pública cresce com cada edição. |
| E2 | **CRÍTICO** | Descoberta externa: 108 tópicos numa URL; home sem description/canonical/OG/JSON-LD; `robots.txt` 404. O acervo é muito maior do que o mundo consegue encontrar. |
| E3 | **ALTO** | Home de 25 MB: a porta de entrada é a página mais pesada; barreira móvel real (público brasileiro em telemóvel). |
| E4 | **ALTO** | Três sistemas de organização sobrepostos sem hierarquia declarada entre eles; a ordem física não segue nenhum — prejudica a leitura sequencial prometida, o fallback sem JavaScript, leitores de ecrã e a manutenção. |
| E5 | **ALTO** | Parte II ("O Fundamento") com 4 verbetes contra 44 secções "Fundamentos" fora dela: a espinha declarada não carrega o acervo. |
| E6 | **MÉDIO** | Pares quase duplicados (`santos`/`santos-guia`; `concilios`/`concilios-guia`) com duas portas no menu e nenhuma marcada como canónica. |
| E7 | **MÉDIO** | Satélites fora do sistema de navegação: sem menu, sem H1, circuito fechado entre 4 páginas + home. |
| E8 | **MÉDIO** | Módulos 7–8 do Curso (lições 37–43) fisicamente depois de "Fontes": o fim do percurso está arquivado depois do aparelho de referências. |
| E9 | **BAIXO** | A vista inicial abre com a promoção do livro, antes de qualquer conteúdo da Linha. |
| E10 | **BAIXO** | `favicon.ico` em 404 (já diagnosticado; correcção atribuída ao Agente 6 na segunda-feira, por decisão do proprietário — registado aqui apenas por completude do quadro de descoberta). |

## ALTERNATIVAS

- **Opção A — Corrigir só a camada de descoberta (sem tocar na organização).** Metadados e partilha nas 6 páginas, `robots.txt`, H1 nas satélites, favicon (já agendado), ligar as satélites ao menu (ou o menu às páginas). Resolve E2 em grande parte e E7 parcialmente. Não toca em E1, E4, E5, E6, E8. Custo: dias (é o Degrau 1 da Fase 1 da Missão 1).
- **Opção B — A + harmonizar os três sistemas por dentro do modelo actual.** Declarar uma hierarquia (sugestão da equipa: o menu é a organização do leitor; as Partes são a espinha narrativa; o Curso é o percurso — e dizer isso no próprio site), reordenar fisicamente o documento por uma das ordens declaradas, fundir os pares duplicados num verbete canónico com remissão, reforçar a Parte II por remissões internas, trazer os módulos 7–8 para junto do Curso. Resolve E4, E5, E6, E8; atenua E9 se o proprietário quiser. Exige a fonte única decidida antes (senão ordena-se duas vezes). Custo: semanas, dentro da Fase 1–2 da Missão 1.
- **Opção C — Reestruturação em URLs próprias (a Fase 4 da Missão 1).** Cada tópico com a sua página; a home vira portal. Resolve E1–E5 e E7 de raiz e dá a cada tópico existência própria nos motores de busca. Custo: o maior (4–8 semanas faseadas na estimativa da Missão 1) e o maior risco de transição. **Decisão exclusivamente do proprietário.**

## RECOMENDAÇÃO DA EQUIPE

**Veredictos às três perguntas:**
1. **Organização dos tópicos: FAZ SENTIDO À SUPERFÍCIE, NÃO NA ESTRUTURA.** O leitor que consulta encontra uma organização clara (menu/busca/A–Z); o documento por baixo está organizado por acréscimo, com três sistemas sobrepostos e uma espinha (as Partes) que não carrega a massa do acervo.
2. **Coerência com a proposta: PARCIAL.** O modelo de dois modos cumpre o que declara; o arco origens→fundamento→defensores existe mas é minoritário no próprio site; o título promete heróis e a entrada abre com um anúncio de livro — duas tensões entre a promessa e a estrutura, ambas corrigíveis sem tocar no conteúdo.
3. **Entrega: DENTRO DO SITE, SIM; PARA FORA, NÃO.** Quem chega, encontra tudo; quem procura no Google encontra 6 URLs e uma página de 25 MB. Hoje, o maior limite do site não é o que ele contém — é quanta gente consegue lá chegar.

**Recomendação:** executar a **Opção A** assim que o proprietário a aprove (barata, sem risco editorial, ataca o problema nº 1 de entrega), preparar a **Opção B** dentro da Fase 1 da Missão 1 (depois da decisão de fonte única), e deixar a **Opção C** como decisão estratégica separada, sem data recomendada — com o acervo estabilizado e a descoberta corrigida, ela pode ser julgada com dados (quantas visitas chegam, por onde entram) em vez de impressões.

## DECISÃO PENDENTE

Do proprietário:
1. Aprovar a Opção A (camada de descoberta) como próximo passo — sim/não/âmbito.
2. Mandar preparar a Opção B (harmonização) como parecer de execução, ou estacioná-la.
3. Registar a Opção C (reestruturação) como decisão estratégica futura, sem compromisso.
4. Nota separada: as tensões E9 (livro à entrada) e do título "Heróis" são de identidade do projecto — a equipa não recomenda mexer sem palavra expressa dele.

**Nada foi implementado nem alterado. Esta avaliação não é autorização.**

— Diretor-Geral (Agente 0), Equipa A Linha da Fé · 4/dez/2026
