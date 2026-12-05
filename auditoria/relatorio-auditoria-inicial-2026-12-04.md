# RELATÓRIO DE AUDITORIA INICIAL — A LINHA DA FÉ
## Missão 1 da Equipa Permanente · 4 de dezembro de 2026
### Diretor-Geral (Agente 0), com os relatórios dos Agentes 1–6 e o contraditório do Editor-Chefe (Agente 4)

**Natureza:** diagnóstico apenas. Nenhum ficheiro do site foi modificado, nenhuma publicação foi feita. Métodos: leitura integral de secções amostradas por todos os agentes; verificação programática (shingles de 12 palavras para duplicação; contagens de ids, links, âncoras e imagens); 30+ verificações factuais cruzadas contra fontes primárias/institucionais e o texto bíblico; medições ao vivo do site em produção (headers, tempos, transferências).

**Nota global consolidada: NÍVEL 3 de 5** — fontes verificadas, sem revisão concluída nem integração feita.

| Camada | Agente | Nota |
|---|---|---|
| Doutrina e teologia | 2 | **4** |
| Páginas de história (satélites) | 4 | **4** |
| Bíblia e exegese | 1 | **3** (verbetes da Parte I: **2**) |
| História da Igreja | 2 | **3** |
| Luso-Brasileiro | 3 | **3** (equilíbrio de `jesuitas-brasil`: **2**) |
| Editorial (integração) | 4 | **3** (integração: **2**) |
| Técnica / Web / SEO | 6 | **3** |
| Visual / UX | 5 | **2** (recursos de apoio: **0–1**; performance visual: **1**) |

---

## 1. DIAGNÓSTICO GERAL

**O site é mais forte do que o esperado na substância e mais fraco do que o esperado na arquitectura.** Frase a frase, o conteúdo é invulgarmente cuidadoso para divulgação católica: nas ~30 verificações factuais e bíblicas feitas pelos agentes, **não se encontrou um único erro de referência bíblica nem de data central** — Sublimis Deus (1537), os seis jesuítas de 1549, Alcácer Quibir, os números de Slave Voyages, as datas de leis régias e encíclicas conferem com precisão de arquivo. A doutrina está tratada com distinções de manual (doutrina definida / magistério / opinião / revelação privada), a revelação privada nunca é apresentada como ensino da Igreja, e a régua de Nougué é cumprida à letra.

**O risco do projecto não é doutrinário nem factual: é estrutural e de governação.** O acervo inteiro está publicado **duas vezes** (medição do Agente 4: 99% do texto de cada página satélite está verbatim dentro do `index.html`), esse ficheiro único pesa **25 MB — 91% dos quais são imagens embutidas em base64** —, e a duplicação **já produziu as suas primeiras contradições** (Bonifácio; cronologia bíblica `eras` × Linha do Tempo). A consistência que hoje se observa é, em parte, um artefacto da duplicação: as páginas concordam porque são o mesmo texto. No dia em que uma correcção for feita num sítio só, o site passa a contradizer-se em público — e é esse dia que a governação tem de antecipar.

A segunda fraqueza transversal é a **marcação epistémica desigual**: o padrão da casa (DOCUMENTADA / PROVÁVEL / ESTIMADA / TRADICIONAL / CONTROVERSA) é aplicado com mestria nas secções longas e na Linha do Tempo ("a fé professa os factos, não o calendário") e está ausente precisamente nos pontos de maior exposição — os verbetes curtos da Parte I, o marco de Ourique, o superlativo do Pantocrator, a estimativa de Lapide sobre Pio XII.

---

## 2. PONTOS FORTES (o que a casa já faz bem)

1. **Solidez doutrinária (Nível 4).** Trindade, Tradição, Cismas, Sedevacantismo, Unção, Virtudes/Graça verificados contra o CIC com citações por parágrafo, correctas. O Magistério "não está acima da Palavra de Deus, mas a serve" (Dei Verbum 10) — formulação exacta.
2. **Tratamento de revelação privada — o ponto mais forte do site.** Três Dias de Trevas abre por negar estatuto doutrinário e desmonta a carta atribuída a Padre Pio como falsificação; Medjugorje está correcto e actualizado (nihil obstat do DDF, 19/set/2024, sem declaração de sobrenaturalidade); Fátima com aprovação de 1930 e terceira parte publicada em 2000 "sem obrigar". Nenhuma secção amostrada apresenta revelação privada como doutrina.
3. **Honestidade histórica onde o tema é tratado.** `inquisicoes` recusa os dois mitos ("milhões queimados" / "nada de grave"), distingue as quatro Inquisições, dá números dentro do consenso e fecha com o Dia do Perdão de 2000. `d-sebastiao.html` é o modelo da casa para temas de revisão dupla: facto, mito e vida cultural em camadas separadas, com o fecho "a Igreja não espera um rei escondido: a Igreja espera Cristo". A secção "A sombra" de `escravidao.html` é substantiva (Dum Diversas, Romanus Pontifex, ordens religiosas detentoras de escravos, Vieira a aceitar a instituição).
4. **Prática de fontes real nas páginas de história e em muitas secções:** blocos "Fontes" com documento + data exacta (Sublimis Deus com cláusula de nulidade; Carta de Caminha com arquivo e primeira edição de 1817; Serafim Leite, Perdigão Malheiro, Perrone-Moisés, Slave Voyages). Blogs e vídeos não fundamentam nenhuma secção amostrada.
5. **Integridade técnica de base:** 0 âncoras quebradas em ~1.700 links internos verificados; URLs limpas; HSTS; formulário de contacto bem construído (honeypot, chave só em variável de ambiente); alt text em 100% das imagens, descritivo e com autor/data frequentes.
6. **Linguagem visual coerente e sóbria:** a mesma pele (CSS idêntico, paleta papel/vinho/dourado, modo escuro) em 6 páginas; tom sem hype em todo o acervo (zero ocorrências de linguagem sensacionalista fora do carrossel noticioso).
7. **O Caminho** é um elemento formativo maduro: 43 lições, progresso visual e guardado, navegação lição a lição. A Linha do Tempo tem um preâmbulo de honestidade cronológica que devia ser exportado para todo o site.

---

## 3. PROBLEMAS ENCONTRADOS (ordenados por gravidade)

### P1 — CRÍTICO/ESTRUTURAL: o site está publicado duas vezes; não há fonte única de verdade
Medição do Editor-Chefe (shingles de 12 palavras): **99%** do texto de `linha-do-tempo.html`, `novenas.html`, `d-sebastiao.html`, `escravidao.html` e `jesuitas-brasil.html` está verbatim dentro do `index.html`. Confirmado estruturalmente pelos Agentes 2, 3, 5 e 6 (ids homónimos no hub; imagens duplicadas em base64 — a Primeira Missa viaja 4× no index + 1× na satélite; 43 imagens distintas em 56 payloads). **Consequências já realizadas, não hipotéticas:**
- **Contradição Bonifácio (Agente 3):** o ensaio diz, correctamente, que a *Representação* de 1823 **nunca foi apresentada** (Assembleia dissolvida a 12/nov/1823); a Linha do Tempo diz que Bonifácio "apresenta à Assembleia Constituinte a proposta". Uma das cópias está errada em público.
- **Cronologia bíblica divergente (Agente 1):** a secção `eras` data Abraão c. 1800 a.C. e o Êxodo c. 1300–1000 a.C.; a Linha do Tempo data c. 2000 e c. 1250 a.C. — duas cronologias para o mesmo leitor, sem explicação.
- Duplicações internas: dois h2 quase idênticos sobre os Concílios (`concilios` / `concilios-guia`); a Novena de S. José completa duas vezes.
O Editor-Chefe **rejeita** qualquer republicação do hub que mantenha os cinco satélites embutidos verbatim.

### P2 — CRÍTICO/EXPERIÊNCIA: a home pesa 25 MB e exclui o leitor móvel
91,2% do `index.html` são 52 imagens em base64 (Agente 6); transferência real ~17,7 MB, **~15–20 s em 4G típico antes de renderizar**, 35–90 s em ligações fracas. O conteúdo editorial são só ~2 MB. As páginas satélite transferem ~26 KB — a arquitectura leve já existe dentro do próprio site. Sem `srcset`, sem cache por imagem, `Cache-Control: max-age=0` em tudo. Para um público brasileiro, muito dele em telemóvel, esta é a maior barreira de leitura do projecto (Agentes 5 e 6, convergentes).

### P3 — ALTO/DESCOBERTA: 108 temas disputam uma única URL; a home é a página mais fraca em SEO
A home **não tem meta description nem canonical**; **zero Open Graph/Twitter Cards e zero JSON-LD em todo o site** (partilhas no WhatsApp/Facebook aparecem sem imagem nem descrição controlada); `/robots.txt` devolve 404; canonical e sitemap apontam para o domínio sem `www`, que redireciona 308 para `www`; as 5 satélites **não têm H1**; **`/novenas` é órfã** (nenhuma página liga para ela) e a home não liga para nenhuma satélite (0 links) — quem entra pela porta principal nunca descobre as páginas dedicadas (Agente 6).

### P4 — ALTO/EDITORIAL: marcação epistémica desigual; quatro pontos concretos
1. **Ourique (1139)** apresentado como facto documentado ("vence e é aclamado rei: nasce Portugal"), quando a historiografia o trata como processo (1139 aclamação tradicional → 1140 uso de *Rex* → 1143 Zamora → 1179 *Manifestis Probatum*) e o Milagre como lenda do séc. XV. É o ponto menos cauteloso do acervo — num tema fundador (Agente 3).
2. **Pio XII / `guerras-mundiais`:** a estimativa de Lapide (700–860 mil judeus salvos) apresentada como facto fechado, sem marcação CONTROVERSA nem menção do debate historiográfico pós-abertura dos arquivos (2020); a crítica enquadrada como nascida de "uma peça de teatro de 1963". Tema de revisão dupla abaixo do padrão que a própria secção das Inquisições estabelece (Agente 2).
3. **Superlativo falso, repetido 2× (Agente 1):** o Pantocrator do Sinai chamado "a imagem/representação de Cristo mais antiga que chegou até nós" — existem imagens dos sécs. III–IV (Dura Europos, catacumbas). O defensável: "um dos ícones em painel mais antigos que sobreviveram".
4. **Tradição como facto nos verbetes da Parte I (Agente 1):** Davi "autor de grande parte dos Salmos" sem qualificação (autoria = revisão dupla obrigatória); "quase todos os apóstolos morreram mártires" como facto simples (documentado só para Tiago Maior; Pedro/Paulo por tradição forte). E o *Testimonium Flavianum* de Josefo apresentado como prova linear, sem a nuance da interpolação parcial (consenso académico).

### P5 — ALTO/LITÚRGICO: uma contradição viva e duas ausências devocionais
- **Antífonas do Ó:** a secção `#advento` diz no corpo "de 17 a 24 de dezembro" e nas suas próprias Fontes "17–23 de dezembro". O correcto é **17–23** (Agente 4). Correcção já escrita nas fontes da própria secção.
- **Novena de Santo André (30/nov–24/dez) ausente** — só aparece no carrossel de notícias. **Novena de Natal (16–24/dez) mencionada mas não publicada**; `novenas.html` promete crescimento e entrega uma única novena (a de S. José, essa correcta e completa) (Agente 4).

### P6 — MÉDIO/LÍNGUA: norma portuguesa híbrida não declarada
Predomina PT-PT ("facto" ×44, "telemóvel", "actualiza") mas irrompe PT-BR sem critério ("no celular", "você", "em nossas vidas"; o próprio roteiro do Terço muda de registo). Para o público brasileiro, ou se adopta PT-BR ou se declara a norma europeia; o meio-termo lê-se como descuido (Agente 4). Registo do roteiro do Terço com sintaxe de devocionário antigo — a verificar originalidade e a atribuir como tradicional, como `novenas.html` já faz bem com a Novena de S. José.

### P7 — MÉDIO/CITAÇÃO: cita-se muito, liga-se quase nada; tradução bíblica anónima
454 ocorrências de "CIC §" mas só **55 links externos** em todo o hub (Agente 4) — o leitor não verifica com um clique. Cadeia de verificação com elos fracos: Catecismo ligado também na edição **espanhola**, Nostra Aetate só em **inglês**, uma mensagem de Leão XIV em **italiano**, para um público lusófono (Agente 2). **A tradução bíblica nunca é nomeada** (Agente 1): misturam-se redações Almeida, Ave-Maria e linguagem litúrgica; há citações entre aspas truncadas sem reticências (Gn 50,20; Êx 25,22) — contra o bom exemplo interno de Êx 3,14 e Rm 11. Zero erros de referência em 14 verificações: o problema é a forma da citação, não a referência.

### P8 — MÉDIO/VISUAL: zero mapas, zero diagramas, legendas e créditos por sistema
A palavra "mapa" surge ~75–99 vezes e **não existe um único mapa geográfico** no site (o "Mapa da Linha" é uma cadeia de elos de navegação). Zero infográficos/diagramas; a Linha do Tempo é uma lista sem eixo visual. 57 `<figure>` e só 12 `<figcaption>`; **1 único crédito de imagem explícito** em todo o acervo. A Primeira Missa de Meirelles (1861) — a imagem mais exposta do site — nunca é dita como reconstrução romântica oitocentista: a nuance infere-se da data, não é declarada (Agente 5; o Agente 3 confirma que as legendas das satélites são melhores que as do hub). Dourado `--gold:#a07d1c` sobre o fundo fica abaixo de 4,5:1 em texto pequeno. Sem botão voltar-ao-topo num documento desta escala.

### P9 — MÉDIO/MANUTENÇÃO: a fonte verdadeira vive fora do repositório; o histórico git cresce ~25 MB/dia
O README declara que o `index.html` "NÃO editar à mão — regenerar pelo pipeline `~/workspace/linhadafe-fase3/split.py`", que vive **fora do repo**. Se essa pasta se perder, editar a home vira cirurgia sobre 25 MB gerados. O `.git` já tem **107 MB com 8 commits** e o vigia diário de notícias faz commit sobre o mesmo ficheiro — crescimento insustentável e merges intratáveis (diff de base64). CSS de ~85 KB duplicado byte a byte em 6 ficheiros. Sem qualquer verificação automática pré-deploy — a integridade actual (0 âncoras quebradas) depende só de cuidado manual (Agente 6). A página da escravidão tem ainda o risco de leitura apologética pela arquitectura (título-tese, documentos contra primeiro, sombra depois) e pela selecção do elenco abolicionista (Agentes 2, 3 e 4, convergentes) — embora o conteúdo da "sombra" seja substantivo.

**Confronto do Editor-Chefe (contraditório):** o Agente 4 contesta a nota 4 das páginas de história como teto e não como média do site, e regista divergência menor com o Agente 2 sobre os números da Inquisição espanhola: estão atribuídos (Kamen), mas apresentados com mais segurança do que os intervalos historiográficos permitem — fica classificado como "precisão que excede a fonte", não como erro. O Editor-Chefe rejeitaria hoje: (1) republicação do hub sem fonte única; (2) `#advento` até corrigir as Antífonas; (3) o bloco de Canudos até distinguir fundação (1893) de guerra (1896–97); (4) a frase introdutória sobre a *In Plurimis* até reflectir que a encíclica exorta e regista libertações, não "saúda a abolição" consumada; (5) qualquer nova secção de revelação privada sem etiqueta epistémica visível na abertura.

---

## 4. LACUNAS PRIORITÁRIAS

### Bíblicas (Agente 1)
1. **Jeremias e Ezequiel sem verbete** — a cadeia salta de Isaías (séc. VIII) para Daniel no Exílio, sem o profeta da queda nem o do exílio. É o buraco central do AT.
2. **A divisão do Reino é anónima:** Roboão e Jeroboão, Acabe e Jezabel — 0 menções; Eliseu, 1. Sem eles, Elias e Isaías perdem o mapa Norte/Sul.
3. **0 menções:** Rute, Caim, Torre de Babel, Melquisedeque, Miqueias e a maioria dos profetas menores; literatura sapiencial quase ausente (Jó sem verbete, Eclesiastes 0, Lamentações 0); Ester sem verbete; período intertestamentário só de lado.
4. **NT narrativo fino:** Parábolas e Bem-aventuranças — **0 menções**; os quatro Evangelhos nunca apresentados como livros; Atos e Cartas só como fonte de citações; Paulo sem tratamento próprio.
5. **Salmos: 3 de 150** em texto completo, sem introdução ao Saltério (géneros, estrutura, uso na Liturgia das Horas — que o site pratica).
6. **Sem secção "a Bíblia como livro"** (autoria, línguas, manuscritos, géneros) — tema de revisão dupla obrigatório, hoje disperso.

### História da Igreja (Agente 2)
1. **Cruzadas sem secção própria** — 42 menções, nenhuma dedicada; só a moldura heroica (heróis militares da Parte III). Faltam 1095, o massacre de Jerusalém (1099), a Quarta Cruzada e 1204 com o perdão de João Paulo II, a cruzada albigense. Tema de revisão dupla por cumprir.
2. **Reforma Protestante sem narrativa própria** (Lutero tratado dentro de Cismas/Tradição/Trento; "Contrarreforma" 3×).
3. **Padres da Igreja sem tratamento sistemático** — Gregório de Nazianzo: 0 ocorrências; Atanásio, Basílio, Crisóstomo, Ambrósio, Leão Magno só de passagem dentro de `concilios`.
4. **Igreja e poder político sem arco próprio** (padroado — crucial para o Brasil —, regalismo, Kulturkampf, perseguições do séc. XX além das Guerras Mundiais).
5. **Caso Galileu sem secção** (6 menções) — é das perguntas que o público mais faz.
6. **Igreja contemporânea fina:** Vaticano II muito citado (89×) mas pouco tratado (recepção, crise pós-conciliar, ecumenismo em acto).

### Luso-Brasileiras (Agente 3)
1. **Formação de Portugal (868–1249)** — só Ourique, e sem qualificação. Faltam São Mamede (1128), Zamora (1143), Lisboa (1147), *Manifestis Probatum* (1179).
2. **Expansão marítima (1415–1500) ausente** — Ceuta, Infante D. Henrique, Bojador, Dias (1488), Tordesilhas (1494), Gama (1498). Sem isto, 1500 "cai do céu".
3. **Colónia para além da missão:** economia (açúcar/ouro), Brasil holandês (1624–1654), bandeirantismo em profundidade, **Guerra Guaranítica/Sete Povos (1750–1756)** — e a evangelização indígena contada também de fora (epidemias, aldeamento como coerção, resistência), hoje quase só de dentro em `jesuitas-brasil.html`.
4. **Independência e Império como história:** 1822 **sem marco próprio na Linha do Tempo**; abolicionismo plural ausente — **Nabuco, Patrocínio, Luís Gama, Rebouças, quilombos; Palmares e Zumbi: 0 menções em todo o site**.
5. **República e Brasil contemporâneo religioso ausentes:** 1889 e separação Igreja–Estado, Aparecida (1717 — hoje só nota de calendário), Frei Galvão e Irmã Dulce (canonizada 2019) sem verbete, Padre Cícero (a tratar como CONTROVERSA), CNBB, Dom Helder, ditadura e redemocratização. Portugal séc. XIX–XX fora de Fátima: extinção das ordens (1834), República de 1910 e perseguição, Concordata de 1940, 25 de Abril.
6. **Frei Henrique de Coimbra** — que celebrou a Primeira Missa — não é nomeado em nenhuma página; outras ordens (franciscanos, beneditinos, carmelitas) e S. João de Brito ausentes.

### Litúrgicas e devocionais (Agentes 1, 4, 5)
1. Antífonas do Ó: corrigir 17–24 → **17–23** (erro, não lacuna — ver P5).
2. **Novena de Santo André** (30/nov–24/dez) por publicar; **Novena de Natal** (16–24/dez) por publicar; `novenas.html` com uma só novena completa.
3. Saltério: 3/150 salmos; introdução ao Saltério por escrever.
4. Recursos visuais litúrgicos inexistentes: roda do ano litúrgico, esquema dos 20 mistérios, estrutura da Missa em diagrama — conteúdo de consulta repetida hoje só em texto.

### Técnicas e visuais (Agentes 5, 6)
1. Mapas geográficos reais (terras bíblicas, viagens de Paulo, expansão cristã, rotas portuguesas, Brasil jesuítico) — a lacuna visual nº 1.
2. Linha do tempo visual com escala declarada.
3. Metadados e partilha (description/canonical/OG/JSON-LD/robots.txt), H1 nas satélites, `/novenas` ligada à malha, home ligada às satélites.

---

## 5. CONTEÚDO QUE PRECISA DE REVISÃO (lista fechada, por ordem de execução sugerida)

**Correcções pontuais (facto ou contradição — dias):**
1. `#advento`: Antífonas do Ó 17–24 → 17–23.
2. Linha do Tempo: marco de Bonifácio — alinhar com o ensaio (a *Representação* nunca foi apresentada).
3. Linha do Tempo/`eras`: harmonizar a cronologia bíblica (Abraão; Êxodo) numa só datação com etiquetas.
4. `cristo` e `jesus-deus`: superlativo do Pantocrator → "um dos ícones em painel mais antigos que sobreviveram".
5. Linha do Tempo: "quase mil anos" do Templo de Salomão → duração correcta do Primeiro Templo (c. 960–586 a.C.).
6. Canudos: "1893–1897" → fundação do arraial 1893; guerra 1896–1897.
7. `escravidao.html`: frase introdutória sobre a *In Plurimis* (exorta e regista libertações; não "saúda a abolição").
8. `d-sebastiao.html`: corpo de 1582 — "nunca houve certeza" → "identificação contestada" (CONTROVERSA).
9. `jesus-deus`: Josefo — distinguir *Testimonium* (controverso) da menção a Tiago (sólida).

**Reequilíbrios (revisão dupla — semanas):**
10. `guerras-mundiais` / Pio XII: marcar Lapide como ESTIMADA/CONTROVERSA e mencionar o debate pós-2020.
11. `jesuitas-brasil.html`: acrescentar a sombra da evangelização (epidemias, aldeamento, resistência, fim violento das missões do sul) — a página, só, lê-se como fundação sem sombra.
12. `escravidao.html`: alargar o elenco da abolição (Nabuco, Patrocínio, Luís Gama, quilombos, agência dos escravizados) e vigiar a arquitectura título→documentos→sombra.
13. Verbetes da Parte I (15): bloco de Fontes próprio + etiqueta epistémica onde aplicável (Davi/Salmos; martírio dos apóstolos; Elias).
14. Normalização de citações bíblicas: nomear a tradução-base, reticências nas truncagens, varredura das citações entre aspas.
15. Links do Catecismo/documentos: uniformizar para as edições em português no vatican.va (eliminar os elos em espanhol/inglês/italiano onde exista edição PT).

**Declarações de governação (decisão do proprietário):**
16. Norma linguística declarada (recomendação da equipa: PT-BR, sendo o público brasileiro — decisão do Charles).
17. Fonte única de verdade para hub × satélites (ver Plano, Fase 1 — decisão do Charles com o Agente 6).

## 6. CONTEÚDO QUE PODE FICAR COMO ESTÁ

- O bloco escatológico completo (8 tópicos) e as secções `inquisicoes`, `cismas`, `sedevacantismo`, `concilios`, `trindade`, `tradicao`, `uncao-enfermos`, `virtudes-graca`, `medjugorje`, `tres-dias-trevas`, `fatima-profecias` — no máximo retoques pontuais (itens 9 e 15).
- `arca-alianca`, `canon-biblia`, `moises-exodo`, `judaismo`, `os-144-mil`, `katechon`, `arrebatamento`, `abominacao-desolacao` — precisam só da normalização de citações (item 14).
- `d-sebastiao.html` na íntegra, salvo o item 8 — é o modelo da casa.
- O método "documentos × sombra" e a secção "A sombra" de `escravidao.html`; as transcrições primárias com grafia actualizada declarada; as legendas das imagens nas satélites.
- A Novena de S. José e o roteiro do Rosário (atribuições semanais correctas por *Rosarium Virginis Mariae*; 20 mistérios completos) — prontos para Nível 4 com a revisão linguística.
- A introdução "Como ler as datas — com honestidade" da Linha do Tempo; a arquitectura de remissões Linha do Tempo ↔ ensaios; a disciplina de ids/âncoras (0 quebradas); o formulário de contacto; a pele visual comum.

---

## 7. PLANO DE CONSTRUÇÃO (Modo A) — faseado, cada fase com aprovação do Charles

**Fase 0 — Correcções pontuais (dias; 1 sessão editorial).** Itens 1–9 da secção 5. Sem escrita nova. Pré-condição: decidir onde se corrige (ver Fase 1) para não corrigir duas vezes — ou corrigir já nas duas cópias com registo.

**Fase 1 — Governação e vitórias técnicas rápidas (1–2 semanas).**
- Decisão do Charles: fonte única (geração das satélites a partir de uma fonte, ou satélites como páginas canónicas e hub como índice) + trazer o pipeline de geração para dentro do repositório e aliviar o histórico git (assets fora dos blobs).
- Degrau 1 do Agente 6 (dias, sem tocar em conteúdo): meta description + canonical da home (alinhar `www`), Open Graph/Twitter nas 6 páginas, `robots.txt`, H1 nas satélites, ligar home↔satélites e tirar `/novenas` do isolamento, cache longo para `/assets/*`, README actualizado.
- Degrau 2 do Agente 6 + pacote inicial do Agente 5 (1–2 semanas): **extrair as 52 imagens do HTML para ficheiros** (WebP, `srcset`, dimensões, lazy) — home de 25 MB → ~2–3 MB de HTML; legendas e créditos sistemáticos com o padrão D. Sebastião; nota de reconstrução nas pinturas-chave; voltar-ao-topo; ajuste do `--gold` em texto pequeno; moldura (header/footer/ARIA) nas satélites.
- Declaração da norma linguística e início da uniformização.

**Fase 2 — Reequilíbrios e revisão dupla (3–5 semanas, em paralelo com a Fase 3).** Itens 10–15 da secção 5, com revisão dupla formal nos temas da lista da Carta (Pio XII/Igreja e poder; colonização e evangelização indígena; escravidão; autoria dos Salmos). Etiquetagem epistémica visível obrigatória nas aberturas de secções de revelação privada e nos marcos TRADICIONAL/CONTROVERSA.

**Fase 3 — Fecho de lacunas por vagas (escrita nova, padrão "documentos à mostra").**
- *Vaga 1 (espinha bíblica):* Jeremias; Ezequiel; a divisão do Reino (Roboão/Jeroboão); Eliseu e o ciclo de Elias (Acabe/Jezabel); Rute. 
- *Vaga 2 (NT e Saltério):* os Evangelhos como livros; Parábolas; Bem-aventuranças/Sermão da Montanha; Paulo; introdução ao Saltério + primeiros salmos adicionais.
- *Vaga 3 (Igreja):* Cruzadas (secção própria, com 1099 e 1204); Padres da Igreja (bloco sistemático); Reforma (narrativa própria); caso Galileu; Igreja e poder (padroado).
- *Vaga 4 (Portugal/Brasil):* formação de Portugal com Ourique qualificado; expansão marítima; colónia além da missão (incl. Guerra Guaranítica); 1822 e Império; abolicionismo plural; Aparecida e Frei Galvão; República e séc. XX em segunda linha.
- *Vaga 5 (visual):* primeiros mapas (4–6: terras bíblicas, Paulo, expansão cristã, Brasil jesuítico) com revisão histórica; linha do tempo visual; diagramas (Missa, ano litúrgico, Rosário). **Só depois da extracção das imagens da Fase 1** — nada de novo entra em base64.

**Fase 4 — Reestruturação (decisão exclusiva do Charles; 4–8 semanas faseadas, se aprovada).** Promover as grandes secções da home a URLs próprias, com a home como portal — resolve de raiz o custo SEO de P3 e o resto da duplicação. Nada nesta fase está autorizado por esta auditoria.

## 8. PLANO DE MANUTENÇÃO CONTÍNUA (Modo B)

1. **Registo de alterações** (padrão da Carta) em cada intervenção: conteúdo alterado, motivo, fontes, agente responsável, data, necessidade de nova aprovação. Ficheiro de registo no repositório.
2. **Vigia de notícias diário:** mantém-se como está (delegação de 30/nov), mas passa a registar cada publicação no registo de alterações e a verificar duplicação contra os destaques dos últimos 7 dias antes de publicar. Recomendação: avaliar, na Fase 1, a migração dos destaques para fora do ficheiro monolítico (reduz o crescimento do git).
3. **Calendário litúrgico editorial:** peças agendadas com antecedência para as datas fortes (modelo já aprovado: Imaculada a 7/dez, Guadalupe a 11/dez); fila permanente: completar o ciclo de novenas (Santo André, Natal, e seguintes por tempo litúrgico).
4. **Varreduras periódicas:** consistência interna (factos cruzados) trimestral; âncoras/ids e links externos semestral; marcação epistémica por amostragem a cada vaga nova; norma linguística em todo o texto novo desde a declaração.
5. **Regra permanente reafirmada:** quem escreve nunca é o único a validar; temas da lista de revisão dupla passam sempre por dois agentes; dúvida doutrinária = rascunho sinalizado, nunca publicação; corte final do Charles em tudo o que é PUBLICADO.

## 9. ESTIMATIVA DE ESFORÇO POR ÁREA

| Área | Esforço | Prazo indicativo | Nota |
|---|---|---|---|
| Correcções pontuais (Fase 0) | Pequeno | dias | 9 itens, sem escrita nova |
| Técnica rápida (Fase 1, degrau 1) | Pequeno | dias | metadados, robots, H1, ligações, cache |
| Extracção de imagens + legendas/créditos (Fase 1) | Médio | 1–2 semanas | maior vitória única de performance |
| Reequilíbrios + revisão dupla (Fase 2) | Médio | 3–5 semanas | Pio XII, jesuítas, escravidão, Parte I, citações |
| Camada bíblica até Nível 4 (vagas 1–2) | Médio-grande | 6–10 semanas (parcialmente dentro da Fase 3) | inclui normalização de citações (1–2 sem.) |
| História da Igreja até Nível 4 (vaga 3) | Médio | 4–6 semanas | sobretudo escrita nova |
| Luso-Brasileiro até Nível 4 (vaga 4) | Médio | 4–6 semanas | vagas 1–3 das lacunas primeiro |
| Saneamento editorial global (norma PT, aparelho de citação com links) | Médio-grande | 4–8 semanas | corre em fundo, secção a secção |
| Visual até Nível 4 (mapas, timeline visual, diagramas) | Médio-grande | 5–8 semanas faseadas | só após a extracção de imagens |
| Reestruturação em páginas próprias (Fase 4, opcional) | Grande | 4–8 semanas faseadas | **decisão exclusiva do Charles** |

As estimativas sobrepõem-se (deduplicação, etiquetagem e aparelho de citação são trabalho partilhado): o programa completo das Fases 0–3 é realista em **~3–4 meses de trabalho de fundo faseado**, não na soma das linhas.

---

## 10. VEREDICTO DO DIRETOR-GERAL

O acervo merece ser governado, não reescrito. A casa tem três activos raros — doutrina sólida, honestidade histórica praticada (não declarada) e um método de datas e fontes que já é o da Carta — e um passivo central: a arquitectura de ficheiro único duplicado, que corrói em silêncio os três activos. A ordem certa é a das fases: corrigir o pontual, governar a fonte, reequilibrar o sensível, e só depois crescer o acervo — porque cada página nova publicada duas vezes aumenta o passivo.

**Nada disto autoriza execução.** As Fases 0–4 aguardam a palavra do Charles, fase a fase; a Fase 4 e as decisões de governação (fonte única, norma linguística, domínio canónico) são dele por natureza.

— Diretor-Geral (Agente 0), Equipa A Linha da Fé · Auditoria inicial concluída em 4/dez/2026, sem qualquer modificação ao site.
