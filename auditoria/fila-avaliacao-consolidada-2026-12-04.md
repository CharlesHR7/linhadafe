# FILA DE AVALIAÇÃO CONSOLIDADA — A LINHA DA FÉ
## Equipa Permanente · Diretor-Geral (Agente 0) · 4 de dezembro de 2026 (noite)
### Documento único: tudo o que aguarda parecer da equipa ou decisão do proprietário

**Origem:** ordem do proprietário — *"intera elas sobre o que vinhamos fazendo, as ideias que eu ja tinha deixado, o que ficou pendente para eles avaliarem, darem o parecer, e dai seguimos"* (briefing completo da equipa, 4/dez/2026).

**Método:** briefing do proprietário cruzado, item a item, com (i) o relatório da Missão 1 (`relatorio-auditoria-inicial-2026-12-04.md`), (ii) o registo da Fase 0 (`parecer-fase-0-2026-12-04.md` + entradas de execução no registo de decisões), (iii) o parecer estrutural (`parecer-estrutura-organizacao-2026-12-04.md`), (iv) o registo de decisões (`registo-decisoes.md`) e (v) o diário da equipa (`diario-equipa.md`). Divergências reconciliadas na secção 7. **Nenhuma implementação foi feita nem autorizada por este documento.**

**Legenda de estados:**
- **DECISÃO PENDENTE** — parecer da equipa já entregue; falta a palavra do proprietário (Etapa B).
- **PARECER PENDENTE** — item identificado e fundamentado, mas a equipa ainda não emitiu parecer §8; falta avaliação (Etapa A) antes de qualquer decisão.
- **DECIDIDO — EM EXECUÇÃO/AGENDADO** — não aguarda nada; consta por completude do quadro.
- **ESTACIONADO** — parqueado pelo proprietário ou pela prática; só sai com palavra expressa dele.

---

## 1. ESTRUTURA

### 1.1 Fonte única de verdade (governação do hub × satélites) — **DECIDIDO — EM EXECUÇÃO** (decisão do proprietário, 5/dez/2026, ~10:59; núcleo da Fase 1)
- **O que é:** o site está publicado duas vezes (duplicação hub × satélites re-medida em 98,3–99,1%); as três cópias do hub já divergiram (md5 diferentes); `split.py` está congelado e o repo é, de facto, a fonte viva.
- **Fundamento:** Missão 1, P1 (CRÍTICO) e P9; parecer da Fase 0 (sugestão §12 do Agente 6, ALTA); parecer estrutural, E1 (CRÍTICO).
- **Decisão do proprietário (5/dez/2026):** o **repositório é a fonte única e viva** do site; a regra provisória torna-se permanente; o **`split.py` está definitivamente aposentado** (arquivado fora do repo, não apagado). Modelo: satélites como páginas canónicas; a home deixa de embutir cópias e passa a ligar às canónicas.
- **Execução em movimento:** plano por fases em `auditoria/plano-migracao-fonte-unica-2026-12-05.md` — Fase 0 (inventário/mapa/salvaguardas, sem tocar no site) → piloto (`d-sebastiao`) → uma satélite de cada vez → fecho. Backup, reversibilidade, revisão dupla onde o conteúdo é tocado, verificação servida e registo antes/depois em cada fase; divergência de fundo entre cópias = paragem e escalonamento. Desbloqueia 1.2 (preparação), 2.3 (fundo) e 4.1.

### 1.2 Opção B do parecer estrutural — harmonização dos três sistemas (Partes × Curso × menu) — **DECIDIDO — PREPARAÇÃO AGENDADA** (5/dez/2026, na Fase 1, após a migração de fonte única)
- **O que é:** declarar a hierarquia entre os três sistemas de organização, reordenar fisicamente o documento por uma ordem declarada, fundir os pares duplicados (`santos`/`santos-guia`, `concilios`/`concilios-guia`) num verbete canónico com remissão, reforçar a Parte II (4 verbetes contra 44 secções "Fundamentos" fora dela) por remissões, e trazer os módulos 7–8 do Curso para junto do percurso. Resolve E4, E5, E6, E8 do parecer estrutural.
- **Fundamento:** parecer estrutural (Alternativa B); corresponde às Fases 1–2 do plano da Missão 1.
- **Decisão do proprietário (5/dez/2026):** a Opção B será **PREPARADA dentro da Fase 1, depois de a migração de fonte única (1.1) assentar**. Preparação = plano/parecer de execução, reportado no relatório diário — **não é execução silenciosa da harmonização**.

### 1.3 Opção C do parecer estrutural = Fase 4 da auditoria — reestruturação em URLs próprias — **REGISTADO COMO FUTURO ESTRATÉGICO** (5/dez/2026 — sem trabalho, sem data)
- **O que é:** cada tópico com a sua página; a home vira portal. Resolve de raiz E1–E5 e E7. Custo estimado na Missão 1: 4–8 semanas faseadas. **Decisão exclusivamente do proprietário.**
- **Fundamento:** parecer estrutural (Alternativa C); Missão 1, §7 Fase 4.
- **Decisão do proprietário (5/dez/2026):** registada como **futuro estratégico**, tal como recomendado — julga-se mais tarde, com dados de visitas (quantas chegam, por onde entram), não com impressões. Nenhum trabalho preparatório fora do turno.

### 1.4 Fase 2 da auditoria — reequilíbrios com revisão dupla (âmbito geral) — **PARECER PENDENTE**
- **O que é:** o pacote de reequilíbrios da §5 da auditoria (itens 10–15) enquanto fase: Pio XII/`guerras-mundiais`, sombra da evangelização em `jesuitas-brasil`, elenco da abolição em `escravidao`, verbetes da Parte I, normalização de citações, links do Catecismo em português. Os itens individuais estão detalhados no grupo 3 (Conteúdo). Como **fase**, nunca foi aprovada.
- **O que precisa a seguir:** parecer §8 da equipa por item ou por sub-pacote (revisão dupla obrigatória nos temas sensíveis), antes de qualquer palavra de execução ao proprietário.

### 1.5 Manutenção estrutural de fundo (git, CSS, verificações) — **PARECER PENDENTE**
- **O que é:** `.git` com 107 MB em 8 commits e crescimento de ~25 MB por commit do vigia diário sobre o ficheiro monolítico; CSS de ~85 KB duplicado byte a byte em 6 ficheiros; nenhuma verificação automática pré-deploy (a integridade actual depende de cuidado manual). Inclui a recomendação da Missão 1 (§8.2) de avaliar a migração dos destaques de notícias para fora do ficheiro monolítico.
- **Fundamento:** Missão 1, P9 e §8.
- **O que precisa a seguir:** parecer do Agente 6 dentro da Fase 1 (a dependência de 1.1 resolveu-se com a decisão de 5/dez/2026; a questão do pipeline fecha-se com a aposentadoria definitiva do `split.py` — não há pipeline para trazer para o repo); nenhuma urgência declarada, mas o custo cresce com cada publicação diária.

---

## 2. DESCOBERTA

### 2.1 Opção A do parecer estrutural — camada de descoberta — **EXECUTADO E VERIFICADO NO AR** (aprovado 4/dez; antecipado pelo proprietário e executado na mesma noite, commit `3c18e70`)
- **O que é:** metadados e partilha nas 6 páginas (meta description, canonical alinhado, Open Graph/Twitter, JSON-LD), `robots.txt`, H1 nas satélites, ligar as satélites ao menu (ou o menu às páginas). Ataca E2 (CRÍTICO) e parte de E7. Custo: dias; sem risco editorial.
- **Fundamento:** parecer estrutural (Alternativa A, recomendada já); Missão 1, P3.
- **Reconciliação:** esta opção **é** o Degrau 1 da Fase 1 da auditoria (§7) — o mesmo trabalho visto por dois documentos. Não contar duas vezes: aprovar a Opção A aprova o Degrau 1.
- **Decisão do proprietário:** APROVADA em 4/dez/2026 — "Aprovo a Opção A (camada de descoberta)".
- **Executado (actualização 4/dez, noite):** o proprietário antecipou a execução ("Vamos antecipar a opção A para já") — implementado pelo Agente 6, revisto, commit `3c18e70`, verificado servido item a item (registo de decisões, entrada de 2026-12-04). Nada resta deste item.

### 2.2 Favicon invisível no Google — **EXECUTADO E VERIFICADO NO AR** (antecipado pelo proprietário, 4/dez à noite; commit `f6202d1`)
- **Estado:** diagnóstico verificado (`/favicon.ico` → 404; ícone só como URIs `data:`, que o Google não usa); inicialmente atribuído à segunda-feira, foi antecipado pelo proprietário ("Pode fazer o favicon junto") e executado na corrida da Opção A: ficheiros reais da marca na raiz (`favicon.ico` 16/24/32/48, SVG, PNG 16/32/48/192/512, apple-touch-icon) e as 6 páginas a apontar para os URLs reais da raiz. Verificação servida: `/favicon.ico` 200 com os tamanhos dentro. Corresponde a E10 do parecer estrutural.
- **O que precisa a seguir:** nada. O Google só actualiza o resultado na próxima indexação (dias) — fora do controlo da equipa.

### 2.3 `/novenas` órfã funcional — **parte de ligação EXECUTADA dentro de 2.1** (4/dez, commit `3c18e70`); parte de fundo EM RESOLUÇÃO pela migração de fonte única (1.1, decidida 5/dez)
- **O que é:** a página já não é órfã no sitemap nem no menu, mas nenhum link interno aponta para ela — todos apontam para a cópia embutida (`#novenas`). É a duplicação (1.1) em miniatura.
- **O que precisa a seguir:** a parte de fundo (duas cópias da devoção) resolve-se com a migração de fonte única (1.1), decidida a 5/dez/2026 — a fase da satélite `novenas.html` é a última do plano (Fase 5), por sazonalidade. Sem parecer separado necessário — registado para não se perder.

### 2.4 Camada temporal de entrada — “A acontecer / Próximos dias” — **EXECUTADO E VERIFICADO NO AR** (5/dez/2026, commit `6a63fb5`)
- **Origem:** observação do proprietário — *“se eu entrar, não encontro de cara uma coisa que está bem aí para acontecer.”*
- **O que é:** uma agenda curta e visível no topo da home, com o que está a decorrer e o que começa nos 14 dias seguintes (máximo de 5 itens), ligando para os destinos já existentes. Hoje deveria mostrar, entre outros: Santo André a decorrer até 24/dez, Imaculada a 8/dez, Guadalupe a 12/dez, a coleta da CNBB a 12–13/dez se confirmada para o ano, e a Novena de Natal a começar a 16/dez.
- **Parecer:** `parecer-agenda-acontecer-home-2026-12-05.md` (§8 completo). Diagnóstico: o carrossel tem 14 slides e só mostra um de cada vez; o calendário e o aviso “Próxima data” estão longe da entrada e não representam intervalos nem campanhas. A camada nova é um índice temporal, não um substituto do carrossel.
- **Classificação:** grupo **DESCOBERTA**, família da Opção A. Não é Opção B, não é Fase 2 e não depende da decisão-mãe 1.1 se a versão 1 ficar limitada à home e não for replicada pelas satélites.
- **Recomendação da equipa:** Alternativa B — modelo híbrido: base litúrgica reutilizada do calendário existente + sobreposição editorial datada para novenas/campanhas; entrada, ordenação e saída automáticas; colocação após a introdução do hero e antes da imagem/carrossel; manutenção mensal breve, sem edição diária. Custo estimado: 2–4 dias de trabalho repartidos.
- **Decisão do proprietário (5/dez/2026, ~10:06):** “Aprovo a agenda híbrida — preparar e executar a versão 1” — Alternativa B aprovada **com execução** no âmbito recomendado. Pacote: `pacote-execucao-agenda-2026-12-05.md`.
- **Executado (5/dez/2026):** v1 no ar na home — bloco híbrido (base litúrgica partilhada do calendário via `window.LDF_FESTAS`, sem segunda cópia + sobreposição editorial datada: Santo André, Novena de Natal, Coleta CNBB 12–13/dez); revisão dupla 4+6 aprovada; simulações de aceitação (5/9/17/24/25 dez) cumpridas também sobre o ficheiro servido; verificação por download + grep. Registo completo em `registo-decisoes.md`. Manutenção mensal da equipa (~20–30 min) + revisões de época; campanhas só com reconfirmação anual. **Nada resta deste item.**

---

## 3. CONTEÚDO EM FALTA (lacunas da Missão 1, §4 — território da Fase 3, não aprovada)

> Estado comum a todo o grupo: **PARECER PENDENTE** — as lacunas estão identificadas e medidas pela auditoria, mas nenhum parecer §8 de vaga foi emitido, e a Fase 3 não foi aprovada. Cada vaga precisa de: parecer da equipa (fontes, classificação epistémica, revisão dupla onde aplicável) → decisão do proprietário → execução. Escrita nova entra sempre pelo padrão "documentos à mostra" e **nunca em base64 novo** (regra da Missão 1 para a Vaga 5).

### 3.1 Vaga bíblica (Agente 1)
- **Jeremias e Ezequiel sem verbete** — a Parte I salta de Isaías para Daniel; é o buraco central do AT e um elo em falta da "linha" (parecer estrutural, pergunta 2).
- **Divisão do Reino anónima:** Roboão/Jeroboão, Acabe/Jezabel — 0 menções; Eliseu, 1. Sem eles, Elias e Isaías perdem o mapa Norte/Sul.
- **Ausências pontuais medidas:** Rute, Caim, Torre de Babel, Melquisedeque, Miqueias e a maioria dos profetas menores — 0 menções; literatura sapiencial quase ausente (Jó sem verbete; Eclesiastes 0; Lamentações 0); Ester sem verbete; período intertestamentário só de lado.
- **NT narrativo fino:** Parábolas e Bem-aventuranças — 0 menções; os quatro Evangelhos nunca apresentados como livros; Atos e Cartas só como fonte de citações; Paulo sem tratamento próprio.
- **Secção "a Bíblia como livro"** (autoria, línguas, manuscritos, géneros) — tema de revisão dupla obrigatória, hoje disperso.
- **Ordem sugerida pela auditoria:** Vaga 1 (Jeremias; Ezequiel; divisão do Reino; Eliseu/ciclo de Elias; Rute) → Vaga 2 (Evangelhos como livros; Parábolas; Bem-aventuranças/Sermão da Montanha; Paulo; Saltério — ver 3.4).

### 3.2 História da Igreja (Agente 2)
- **Cruzadas sem secção própria** — 42 menções, nenhuma dedicada; faltam 1095, o massacre de Jerusalém (1099), a Quarta Cruzada/1204 com o perdão de João Paulo II, a cruzada albigense. **Revisão dupla obrigatória.**
- **Reforma Protestante sem narrativa própria** (Lutero disperso por Cismas/Tradição/Trento; "Contrarreforma" 3×). **Revisão dupla.**
- **Padres da Igreja sem bloco sistemático** — Gregório de Nazianzo: 0 ocorrências; Atanásio, Basílio, Crisóstomo, Ambrósio, Leão Magno só de passagem.
- **Caso Galileu sem secção** (6 menções) — das perguntas que o público mais faz.
- **Igreja e poder político sem arco próprio** (padroado — crucial para o Brasil —, regalismo, Kulturkampf, perseguições do séc. XX).
- **Igreja contemporânea fina:** Vaticano II citado 89× mas pouco tratado (recepção, crise pós-conciliar, ecumenismo em acto).

### 3.3 Luso-Brasileiro (Agente 3)
- **Formação de Portugal (868–1249)** — só Ourique, e sem qualificação (ver também 3.5). Faltam São Mamede (1128), Zamora (1143), Lisboa (1147), *Manifestis Probatum* (1179).
- **Expansão marítima (1415–1500) ausente** — Ceuta, Infante D. Henrique, Bojador, Dias (1488), Tordesilhas (1494), Gama (1498). Sem isto, 1500 "cai do céu" — elo em falta nomeado também pelo parecer estrutural.
- **Colónia para além da missão:** economia (açúcar/ouro), Brasil holandês (1624–1654), bandeirantismo em profundidade, Guerra Guaranítica/Sete Povos (1750–1756); evangelização indígena contada também de fora (epidemias, aldeamento como coerção, resistência).
- **Independência e Império:** 1822 **sem marco próprio na Linha do Tempo**; abolicionismo plural ausente — Nabuco, Patrocínio, Luís Gama, Rebouças, quilombos; **Palmares e Zumbi: 0 menções em todo o site**.
- **República e Brasil religioso contemporâneo:** 1889 e separação Igreja–Estado; **Aparecida (1717) — hoje só nota de calendário; Frei Galvão e Irmã Dulce (canonizada 2019) sem verbete**; Padre Cícero (tratar como CONTROVERSA); CNBB, Dom Helder, ditadura e redemocratização. Portugal séc. XIX–XX fora de Fátima (extinção das ordens 1834, República de 1910, Concordata de 1940, 25 de Abril).
- **Frei Henrique de Coimbra** — celebrou a Primeira Missa e não é nomeado em nenhuma página; outras ordens (franciscanos, beneditinos, carmelitas) e S. João de Brito ausentes.

### 3.4 Litúrgico e devocional (Agentes 1, 4, 5)
- **Salmos: 3 de 150** em texto completo; falta a introdução ao Saltério (géneros, estrutura, uso na Liturgia das Horas — que o site pratica).
- **Novenas de Santo André e de Natal — PUBLICADAS (5/dez/2026, commit `7bd027d`, verificadas no ar)** por decisão expressa do proprietário («A equipa prepara e publica as duas novenas», 5/dez ~09:03), dentro da curadoria plena de 28/nov. Detalhe no registo de decisões. `novenas.html` promete crescimento e entrega uma novena completa (S. José). Nota de sazonalidade: ambas as novenas têm janela litúrgica a decorrer ou iminente em dezembro — se o proprietário quiser alguma ainda neste ciclo, a palavra tem de vir antes do parecer de vaga genérico.
- **Fila permanente do calendário litúrgico** (modelo das peças datadas já aprovadas): completar o ciclo de novenas por tempo litúrgico.

### 3.5 Reequilíbrios e correcções de marcação (Fase 2 — itens 10–15 da auditoria, §5) — **PARECER PENDENTE** (revisão dupla)
Estes itens **não são lacunas nem Fase 0**: são revisões de conteúdo existente, pendentes de parecer próprio. O briefing do proprietário não os listava individualmente; entram aqui por reconciliação com a auditoria.
- **10 — Pio XII / `guerras-mundiais`:** a estimativa de Lapide (700–860 mil judeus salvos) está apresentada como facto fechado; falta marcação ESTIMADA/CONTROVERSA e a menção do debate pós-abertura dos arquivos (2020). Inclui a divergência registada do Editor-Chefe sobre os números da Inquisição espanhola ("precisão que excede a fonte", não erro). **Revisão dupla.**
- **11 — `jesuitas-brasil`:** acrescentar a sombra da evangelização (epidemias, aldeamento, resistência, fim violento das missões do sul) — a página, só, lê-se como fundação sem sombra (nota 2 do Agente 3, a mais baixa da auditoria). **Revisão dupla.**
- **12 — `escravidao`:** alargar o elenco da abolição (liga a 3.3) e vigiar a arquitectura título→documentos→sombra (risco de leitura apologética assinalado por três agentes).
- **13 — Verbetes da Parte I (15):** bloco de Fontes próprio + etiqueta epistémica onde aplicável — inclui os pontos P4 da auditoria: Davi "autor de grande parte dos Salmos" sem qualificação (autoria = revisão dupla); "quase todos os apóstolos morreram mártires" como facto simples; e a qualificação de **Ourique (1139)** como processo (1139→1140→1143→1179) com o Milagre marcado como lenda do séc. XV — "o ponto menos cauteloso do acervo".
- **14 — Normalização de citações bíblicas:** nomear a tradução-base (hoje anónima; misturam-se Almeida, Ave-Maria e linguagem litúrgica), reticências nas citações truncadas (Gn 50,20; Êx 25,22). Zero erros de referência — é a forma, não o fundo.
- **15 — Links do Catecismo/documentos:** 454 ocorrências de "CIC §" mas só 55 links externos; uniformizar para as edições em português no vatican.va (há elos em espanhol, inglês e italiano para um público lusófono).

---

## 4. EXPERIÊNCIA

### 4.1 Extracção das imagens da home (25 MB → ~2–3 MB de HTML) — **DESBLOQUEADO** (1.1 decidido 5/dez/2026; arranca após a migração de fonte única)
- **O que é:** 52 imagens em base64 são 91,2% do `index.html`; transferência real ~17,7 MB, ~15–20 s em 4G antes de renderizar. Extrair para ficheiros (WebP, `srcset`, dimensões, lazy), com cache longo para `/assets/*`. É E3 (ALTO) do parecer estrutural e a maior vitória única de performance do projecto.
- **O que precisa a seguir:** parecer do Agente 6 (com o Agente 5) dentro da Fase 1; a dependência de 1.1 está **resolvida pela decisão de 5/dez/2026** — o trabalho arranca quando a migração de fonte única fechar (plano `auditoria/plano-migracao-fonte-unica-2026-12-05.md`, Fase 6), para não se fazer duas vezes. **Pré-condição da Vaga 5 visual (4.3):** nada de novo entra em base64.

### 4.2 Legendas, créditos e moldura das satélites — **PARECER PENDENTE** (Degrau 2 da Fase 1, pacote do Agente 5)
- **O que é:** 57 `<figure>` e só 12 `<figcaption>`; 1 único crédito de imagem explícito em todo o acervo; a Primeira Missa de Meirelles (1861) nunca declarada como reconstrução romântica oitocentista; dourado `--gold:#a07d1c` abaixo de 4,5:1 em texto pequeno; sem botão voltar-ao-topo; satélites sem moldura completa (header/footer/ARIA) — a parte de navegação das satélites está em E7/Opção A (2.1), a parte de legenda/crédito está aqui.
- **O que precisa a seguir:** parecer conjunto 5+6 com o padrão já existente (as legendas das satélites são o modelo interno).

### 4.3 Recursos visuais inexistentes (Vaga 5 visual) — **PARECER PENDENTE**
- **Mapas geográficos: zero** — a palavra "mapa" surge ~75–99 vezes e não existe um único mapa (o "Mapa da Linha" é uma cadeia de elos). Lacuna visual nº 1: terras bíblicas, viagens de Paulo, expansão cristã, rotas portuguesas, Brasil jesuítico (4–6 primeiros mapas, com revisão histórica).
- **Linha do Tempo sem eixo visual** (é uma lista); diagramas inexistentes: estrutura da Missa, roda do ano litúrgico, esquema dos 20 mistérios do Rosário — conteúdo de consulta repetida hoje só em texto.
- **O que precisa a seguir:** parecer do Agente 5 (com revisão histórica dos Agentes 1–3 por mapa); **só depois de 4.1** (extracção de imagens).

### 4.4 Itens estacionados de experiência — **ESTACIONADO**
- **Carrossel de notícias: `aria-labels` desfasados em um** (acessibilidade). Achado menor, parqueado.
- **O que precisa a seguir:** palavra do proprietário para desparquear, ou absorção num futuro pacote de acessibilidade do Agente 6 (a equipa pode propô-lo nesse parecer).

### 4.5 Modo de aprendizagem gamificado (tipo Duolingo) no módulo de catequese — **PARECER PENDENTE — HORIZONTE LONGO** (registado 4/dez/2026, ~23:18)
- **Origem:** ideia exploratória do proprietário, ao abrigo do Protocolo de Governança — *"considera também para o Linha da Fé no módulo de catequese"*; a mesma moldura de horizonte que ele deu à ideia gémea do lado do Hangar 101: **"para o final de tudo, lá no fim, quando o app já tiver consolidado"**. Frase exploratória não é autorização: o item entra em Etapa A e senta-se na fila, visível e **não iniciado**, até o turno normal da equipa o alcançar.
- **O que é (a avaliar):** um modo de aprendizagem de formato gamificado aplicado à catequese — lições progressivas em doses pequenas, ciclos de revisão espaçada, verificações de conhecimento — sobre o material catequético existente (o Curso e os Fundamentos), não um produto novo ao lado.
- **A questão central da avaliação (doutrinal/editorial, antes de qualquer desenho):** a catequese é **formação, não entretenimento**. O parecer §8 terá de dizer onde a mecânica de jogo **serve** a aprendizagem (memorização, hábito diário, revisão que fixa) e onde **trivializaria** o conteúdo (pontos e sequências sobre matéria sagrada, competição entre fiéis, recompensas como fim) — e se há uma forma que passe nesse crivo. A régua da casa governa (Cristo e a Igreja: Bíblia, S. Tomás, CIC); matéria de formação pede o cuidado da revisão dupla.
- **Pré-condições declaradas:** pressupõe a casa consolidada — as decisões de estrutura (1.1, 1.3) e o lugar definitivo do Curso resolvidos. Sem data, sem urgência, sem qualquer trabalho preparatório fora do turno.
- **O que precisa a seguir:** nada agora. Quando o turno normal da equipa chegar a este item: parecer §8 conjunto (Agentes 1 e 2 no fundo doutrinal/catequético, 4 na revisão, 5 e 6 na forma e na viabilidade) → decisão do proprietário.

### 4.6 Medição e visualização dos frutos (visitas, funil do Curso, sinais de perseverança) — **DECIDIDO: Alternativa C — EM EXECUÇÃO** (decisão do proprietário 5/dez/2026, ~11:36)
- **Origem:** ideia do proprietário — «Se o nosso trabalho não for capaz de converter as almas para Cristo, estamos falhando. Podemos criar meios de visualizar isso — contador de visitas, quantas pessoas iniciaram o curso de catequese, quantas concluíram, etc.? Coloca para a equipe avaliar.»
- **Facto de base (verificado no código):** o site **não mede nada** — nenhuma analítica instalada; o progresso do Curso («O Caminho», 43 lições/8 módulos) vive só no `localStorage` de cada aparelho, invisível para a casa. Os indicadores que a carta atribui aos Agentes 7/8 (visitantes, recorrentes, páginas, pesquisas no Google) não têm instrumento nenhum.
- **Moldura (Agente 04, governa o item):** a conversão é obra da graça e **não se conta** (1 Cor 3,6; contra o censo de David, 2 Sm 24). Medem-se **sinais visíveis** — chegada, perseverança, abandono por módulo, regressos, vida de oração servida — como **mordomia** do trabalho. Painel interno chama-se **«Sinais do caminho»**, com nota fixa: *contamos passos, não conversões*.
- **Parecer:** `auditoria/parecer-medicao-frutos-2026-12-05.md` — recomendação **Alternativa C, custo zero, nada público**: (1) Vercel Web Analytics (script = Nível 2; ativação no painel = clique do proprietário na conta dele); (2) Google Search Console (conta dele); (3) sinais anônimos e agregados do funil do Curso (começaram/por módulo/concluíram — «aparelhos», auto-declarado, sem cookies nem identificação) como código de Nível 2 **depois da migração de fonte única** (o script do Caminho está duplicado; instrumentar agora é trabalho a dobrar); painel consolidado no relatório semanal. **Contador público de visitas rejeitado** (vaidade, idioma datado, métrica fraca); testemunho público sazonal de frutos só por decisão expressa dele (identidade/reputação). Ferramentas pagas (Plausible) = Nível 3, sem vantagem decisiva nesta escala.
- **Decisão do proprietário (5/dez/2026, ~11:36): Alternativa C APROVADA** — medir por dentro, **nada público**; contador público de visitas **NÃO** (decidido); testemunho público sazonal fica como decisão separada futura, não aprovada.
- **Execução (5/dez/2026):** **Fase 1 — código no ar:** script do Vercel Web Analytics (snippet oficial HTML: shim `window.va` + `/_vercel/insights/script.js`) nas 6 páginas públicas, commit `2da5d11`, **verificação servida** (6/6 páginas servem 200 com o snippet). Inerte até à **ativação no painel Vercel = ato do proprietário** (passo-a-passo de 1 minuto em `auditoria/actos-proprietario-medicao-2026-12-05.md`) — **PENDENTE dele**. **Fase 2 — Search Console:** método recomendado preparado (propriedade de Domínio + TXT no DNS; alternativa: prefixo do URL + etiqueta HTML colocada pela equipa) no mesmo ficheiro de atos — verificação é ato dele na conta Google. **Fase 3 — DESENHO apenas:** `auditoria/desenho-sinais-funil-fase3-2026-12-05.md` (sinais anônimos e agregados: `curso_inicio`/`curso_modulo`/`curso_concluido`, novenas, Terço, leitura do NT, cliques da agenda; emissão só em transições; transporte por preferência). **Dependência registada: a implementação da Fase 3 só corre depois da fase piloto da migração de fonte única (item 1.1).**
- **Moldura em vigor:** secção «Medição — Sinais do caminho» escrita na carta `EQUIPE.md` (1 Cor 3,6 + nota fixa «Contamos passos, não conversões…»); os relatórios semanais passam a usar essa linguagem e a secção «Sinais do caminho» quando houver dados.
- **O que precisa a seguir:** os dois atos curtos do proprietário (ativação Vercel; verificação Search Console) — sem prazo; a Fase 3 aguarda a dependência 1.1. Nada público, nenhum gasto.

---

## 5. IDENTIDADE

### 5.1 Livro à entrada (E9 do parecer estrutural) — **DECISÃO PENDENTE** (só com palavra expressa dele)
- **O que é:** a vista inicial do site abre com `#o-barqueiro` — a promoção do livro é o primeiro bloco da página, antes de qualquer conteúdo da Linha. Tensão entre a ordem da entrada e a proposta do site.
- **O que precisa a seguir:** palavra expressa do proprietário; a equipa não recomenda mexer sem ela (decisão nº 4 do parecer estrutural).

### 5.2 Título "Heróis do Cristianismo" vs. massa do acervo — **DECISÃO PENDENTE** (só com palavra expressa dele)
- **O que é:** o título promete heróis; os heróis são 11 verbetes da Parte III numa obra cuja massa é catequese e apologética (44 "Fundamentos" + 25 "Aprofundamento"). Não é defeito de conteúdo — é tensão entre a promessa da porta e a casa real.
- **O que precisa a seguir:** palavra expressa do proprietário (decisão nº 4 do parecer estrutural). Nenhuma das resoluções possíveis (mudar a promessa, crescer a Parte III, declarar o âmbito) se prepara sem ele dizer que quer mexer nisto.

### 5.3 Norma linguística declarada — **DECIDIDO: PT-BR** (proprietário, 5/dez/2026 — em vigor; normalização gradual em curso)
- **O que é:** norma híbrida não declarada — predomina PT-PT ("facto" ×44, "telemóvel") mas irrompe PT-BR sem critério ("no celular", "você"); o próprio roteiro do Terço muda de registo. A equipa recomendou na auditoria **PT-BR** (o público é brasileiro).
- **Decisão do proprietário (5/dez/2026):** **a norma da casa é o português do Brasil**, com efeitos imediatos. Texto novo nasce em PT-BR; o acervo normaliza-se **gradualmente** como trabalho editorial de Nível 1 nos ciclos diários (estimativa da auditoria: 4–8 semanas em fundo) — **sem reescrita em bloco**. A norma está escrita na carta (`EQUIPE.md`, secção «Norma linguística»). Inclui verificar a originalidade do registo do roteiro do Terço e atribuí-lo como tradicional, como `novenas.html` já faz com a Novena de S. José. Textos citados verbatim (Escritura, orações tradicionais) não se "corrigem" para a norma.

### 5.4 Verbete de S. Francisco Xavier — **ESTACIONADO**
- **O que é:** entrada sobre S. Francisco Xavier parqueada (sem parecer emitido; sem fundamentação registada além do parqueamento).
- **O que precisa a seguir:** palavra do proprietário para desparquear e mandar avaliar (Agentes 2/3, com revisão do 4), ou confirmação de que fica parqueado.

---

## 6. FORA DA FILA — já decidido, executado ou fora do âmbito da equipa (por completude do quadro)

- **Fase 0 — FECHADA:** bloco de 8 correcções (commit `9d9439a`) + item 3 cronologia Abraão/Êxodo com a nota E2b (commit `cf72fcc`), ambos executados e verificados no ar em 4/dez. Nada pendente.
- **Peças datadas — APROVADAS E AGENDADAS:** destaque da Imaculada Conceição (segunda 7/dez, véspera da solenidade) e peça de Guadalupe (sexta 11/dez) — publicar dentro da régua, verificar no ar, reportar. Jobs activos.
- **Radar diário de notícias — EM OPERAÇÃO** (delegação de 30/nov): publica dentro da régua e reporta; não aguarda avaliação. (A recomendação de fundo sobre os destaques saírem do ficheiro monolítico está em 1.5.)
- **Roteiro do Rosário — NO AR** (2/dez): 20 mistérios com "O que dizer"/"O que meditar", no hub e na exportação-fonte. A ressalva de registo linguístico está em 5.3.
- **Fecho da conta Netlify — ACTO PESSOAL DO PROPRIETÁRIO:** a migração para Vercel/GitHub dele está completa (30/nov); fechar a conta antiga é acto dele, fora do âmbito da equipa.
- **Curadoria contínua dentro da régua (28/nov) — EM OPERAÇÃO:** não é item de fila; dúvida doutrinária = rascunho, corte final sempre dele.

---

## 7. RECONCILIAÇÕES E LACUNAS DE REGISTO (o que o cruzamento encontrou)

1. **Opção A = Degrau 1 da Fase 1.** O parecer estrutural e o plano da auditoria descrevem o mesmo trabalho com dois nomes; esta fila conta-o uma só vez (item 2.1). Idem: Opção C = Fase 4 (item 1.3).
2. **Itens 10–15 da auditoria (§5) não vinham no briefing** como itens individuais — são os reequilíbrios da Fase 2. Entram na fila (3.5) para não ficarem órfãos entre "fase não aprovada" e "item esquecido".
3. **Os itens estacionados (S. Francisco Xavier; aria-labels do carrossel) não constavam** do registo de decisões nem do diário antes deste documento — existiam só no briefing/histórico. Ficam agora registados nesta fila (4.4 e 5.4) com estado ESTACIONADO.
4. **A carta da equipa (`EQUIPE.md`, secção "Primeira missão") está desactualizada:** diz que a Fase 0 "aguarda a palavra do Charles" — a Fase 0 está integralmente executada desde 4/dez. Correcção da carta é acto editorial interno; fica assinalada para a próxima actualização da carta pelo Diretor-Geral (sem urgência, sem efeito no site).
5. **A primeira entrada do registo sobre a Fase 0** ("item 3 adiado") foi ultrapassada pelas entradas seguintes do próprio registo (verificação → aprovação em bloco → execução verificada). O caminho está completo no registo; não há contradição de fundo, só leitura cronológica.
6. **A Missão 1 descreveu a home como página única rolável;** o parecer estrutural actualizou: modo de páginas por JavaScript, menu completo, busca (236 entradas), A–Z. A fila usa a descrição actual; a descoberta interna está melhor do que a Missão 1 registou — a externa, não.
7. **Nenhum item do briefing ficou sem correspondência** nos documentos da equipa, e nenhum item pendente dos documentos ficou fora desta fila, à excepção dos já executados (secção 6).

---

## 8. ORDEM SUGERIDA DE ATAQUE (recomendação do Diretor-Geral — não é decisão)

1. **Decisões rápidas dele (uma sessão):** Opção A (2.1) — FEITA 4/dez · Opção B (1.2), Opção C (1.3) e norma linguística (5.3) — **FEITAS 5/dez/2026** (B: preparar na Fase 1 pós-migração · C: futuro estratégico · 5.3: PT-BR em vigor). As tensões de identidade (5.1, 5.2) só quando ele quiser.
2. **A decisão-mãe:** fonte única (1.1) — **DECIDIDA 5/dez/2026**; migração em execução por fases (plano próprio) — destrava 1.2 (preparação), 2.3 (fundo) e 4.1.
3. **Pareceres a preparar pela equipa (Etapa A), por esta ordem:** Fase 1 completa (1.1 + 2.1 + 4.1 + 4.2 + 1.5) → reequilíbrios da Fase 2 por sub-pacote (3.5) → Vaga 1 bíblica (3.1) → restantes vagas por área (3.2, 3.3, 3.4) → visual (4.3, depois de 4.1).
4. **Sazonalidade a vigiar:** novenas de Santo André e de Natal (3.4) têm janela em dezembro — se forem para avançar neste ciclo, a decisão precede a ordem genérica acima.

**Nada foi implementado. Esta fila é o mapa do que falta avaliar e decidir — daqui seguimos, item a item, pela ordem que o proprietário aprovar.**

— Diretor-Geral (Agente 0), Equipa A Linha da Fé · 4/dez/2026
