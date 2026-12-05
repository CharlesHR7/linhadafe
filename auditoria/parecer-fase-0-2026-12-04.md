# PARECER — FASE 0 DA AUDITORIA INICIAL (9 CORRECÇÕES PONTUAIS)
## Equipa Permanente A Linha da Fé · Diretor-Geral (Agente 0) · 4 de dezembro de 2026
### Etapa A (AVALIAÇÃO) do Protocolo de Governança — nenhuma alteração foi feita ao site.

---

## PROPOSTA

A recomendação da própria auditoria inicial (relatório de 4/dez/2026, §5 "Correcções pontuais" e §7 "Fase 0"): executar, numa sessão editorial de dias e sem escrita nova, as 9 correcções de facto ou de contradição interna identificadas no acervo:

1. `#advento`: Antífonas do Ó 17–24 → 17–23.
2. Linha do Tempo: marco de Bonifácio — alinhar com o ensaio (a *Representação* nunca foi apresentada).
3. Linha do Tempo/`eras`: harmonizar a cronologia bíblica (Abraão; Êxodo) numa só datação com etiquetas.
4. `cristo` e `jesus-deus`: superlativo do Pantocrator → "um dos ícones em painel mais antigos que sobreviveram".
5. Linha do Tempo: "quase mil anos" do Templo de Salomão → duração correcta do Primeiro Templo (c. 960–586 a.C.).
6. Canudos: "1893–1897" → fundação do arraial 1893; guerra 1896–1897.
7. `escravidao.html`: frase sobre a *In Plurimis* (exorta e regista libertações; não "saúda a abolição").
8. `d-sebastiao.html`: corpo de 1582 — "nunca houve certeza" → "identificação contestada" (CONTROVERSA).
9. `jesus-deus`: Josefo — distinguir *Testimonium* (controverso) da menção a Tiago (sólida).

## ESPECIALISTAS CONSULTADOS

- **Agente 4 — Editor-Chefe e Revisor Científico:** verificação editorial integral dos 9 itens contra o repositório (strings exactas, ficheiros, linhas, cópias), redacções de substituição e veredicto de forma de aprovação.
- **Agente 1 — Pesquisador Bíblico e Exegético, com o Agente 2 — Historiador da Igreja:** verificação factual dos itens 1, 3, 4, 5 e 9 contra fontes primárias/institucionais e o consenso académico.
- **Agente 3 — Historiador Luso-Brasileiro:** verificação factual dos itens 2, 6, 7 e 8 contra a fonte primária e a historiografia.
- **Agente 6 — Arquitecto Digital, Web e SEO:** pré-condição técnica de execução (duplicação hub × satélites, pipeline `split.py`, onde cai cada correcção).
- **Agente 0 — Diretor-Geral:** greps directos de confirmação no repo e consolidação (este parecer).

## PARECER TÉCNICO

**As 9 correcções estão factualmente confirmadas — nenhuma caiu.** Mas a verificação encontrou **dois erros na própria formulação da auditoria** e **três problemas de âmbito** que o §5 não via. Aprovar o §5 "tal e qual" transferiria decisões editoriais para quem executa, o que o Protocolo (§5/§7) proíbe. O parecer corrige-os aqui:

**Item 1 — Antífonas do Ó. CONFIRMADO, com âmbito cirúrgico.** Correcto: 17–23 (sete antífonas do *Magnificat* nas Vésperas de 17 a 23; DOCUMENTADA — Agentes 1/2). A frase errada existe **só** no corpo de `#advento`, em **dois** ficheiros: `index.html` (l. 3951) e `novenas.html` (l. 1295, verbatim) — esta terceira cópia não estava associada à correcção pela auditoria (Agente 6). **Armadilha:** na mesma secção, as Fontes dizem "os dias 17 a 24 de dezembro são de preparação imediata" — e isso está **correcto** (Normas Gerais do Ano Litúrgico, nn. 39–42). Uma substituição global de "17 a 24" criaria um erro novo. Corrigir apenas a frase do corpo, nos dois ficheiros.

**Item 2 — Bonifácio. CONFIRMADO — e é um duplo erro.** A Linha do Tempo (`linha-do-tempo.html` l. 1435; `index.html` l. 5595) diz "apresenta à Assembleia Constituinte a proposta… **A proposta não passa**". Não houve apresentação nem votação: a Advertência da edição de Paris (1825) regista que a *Representação* "estava para ser apresentada" quando a Assembleia foi dissolvida (12/nov/1823) e o autor preso e deportado (Agente 3). A versão correcta já existe no ensaio (`escravidao.html` l. 1148). Redacção exacta no Anexo.

**Item 3 — Cronologia bíblica. CONFIRMADO como divergência; NÃO é uma correcção mecânica.** Há **três** loci, não dois: `eras` (só no hub: Patriarcas "c. 1800 a.C."; Êxodo "c. 1300–1000 a.C."), Linha do Tempo ("c. 2000–1700 a.C."; Êxodo "c. 1250 a.C.") e as Fontes de `#judaismo` (`index.html` l. 11471: "Abraão, c. 1800 a.C."). Nenhuma das datações é "o erro": ambas são cronologias tradicionais aproximadas e etiquetadas. Os Agentes 1, 2 e 4 convergem: harmonizar **pela forma** — intervalo único etiquetado nos três loci (Patriarcas c. 2000–1800 a.C., TRADICIONAL/ESTIMADA; Êxodo séc. XIII a.C./c. 1250 na datação baixa, com a datação alta c. 1446 registada, ESTIMADA/CONTROVERSA). Escolher um vencedor seria precisão artificial, que a Carta proíbe. **Por ser uma escolha editorial e não um facto, este item vai a decisão em separado (ver Recomendação).**

**Item 4 — Pantocrator. CONFIRMADO.** Duas ocorrências, **só** no hub, com formulações diferentes (`#cristo` l. 7026: "a representação de Cristo mais antiga que chegou até nós"; `#jesus-deus` l. 12162: "a imagem mais antiga de Cristo que chegou até nós"). O ícone é do séc. VI e um dos mais antigos em painel; existem imagens dos sécs. III–IV (Dura-Europos, catacumbas) — DOCUMENTADA (Agentes 1/2). Cada ocorrência precisa da sua substituição gramaticalmente ajustada (Anexo); não reforçar para novo superlativo.

**Item 5 — Templo de Salomão. CONFIRMADO, com fecho de ambiguidade.** "Por quase mil anos" (`linha-do-tempo.html` l. 1187; `index.html`) é insustentável: Primeiro Templo c. 960–586 a.C. ≈ 370 anos (Agentes 1/2). Mas a frase diz "o Templo" sem "Primeiro" — a substituição tem de fechar a leitura que somaria o Segundo Templo: "por cerca de 370 anos, até ser destruído pelos babilónios em 586 a.C." (Anexo).

**Item 6 — Canudos. CONFIRMADO.** Quatro ocorrências da data corrida (título e Fontes, em `d-sebastiao.html` ll. 1123/1187 e `index.html` ll. 5948/6012). Fundação do arraial: 1893; guerra: 7/nov/1896 – outubro/1897 (Agente 3). A correcção não é uma troca seca de datas: sem as palavras "fundação"/"guerra", perde-se informação (Anexo).

**Item 7 — *In Plurimis*. CONFIRMADO o vício; ERRADA a localização indicada pela auditoria.** ⚠️ O §5 chama-lhe "frase introdutória" — não é. A introdução nem menciona a encíclica, e o parágrafo junto à citação **já está correcto** (`escravidao.html` l. 1169: "regista as alforrias feitas no Brasil em sua honra e exorta os bispos a promoverem a abolição completa"). A frase defeituosa é a de **fecho**, no bloco "Em uma frase para guardar" (`escravidao.html` l. 1180; cópia no hub): "e Roma saudou a abolição oito dias antes da Lei Áurea". A *In Plurimis* (5/mai/1888) regista as alforrias do jubileu e exorta (§21) à abolição completa ainda por vir; a Lei Áurea é de 13/mai/1888 (Agente 3). Executar pelo §5 à letra arriscava "corrigir" o parágrafo certo e deixar o erro no ar. Substituição exacta no Anexo, só na frase de fecho.

**Item 8 — Corpo de D. Sebastião. CONFIRMADO COM AJUSTE, em três formulações.** Há três textos com o mesmo absoluto: corpo (`d-sebastiao.html`, "nunca houve certeza"), Fontes ("nunca foi identificado com certeza") e marco da Linha do Tempo ("o corpo nunca foi identificado com certeza"). Houve identificação formal à época (auto de entrega em Ceuta, 1578; trasladação para os Jerónimos por ordem de Filipe II, 1582), contestada então e desde então — o rótulo honesto é **"identificação contestada" (CONTROVERSA)**; "nunca houve certeza" apaga a identificação que existiu (Agente 3). Corrigir as três formulações uniformemente, com a etiqueta dentro da frase (Anexo).

**Item 9 — Josefo. CONFIRMADA a substância; a correcção é uma REESCRITA, não uma anotação.** ⚠️ A palavra "Testimonium" **não existe** no site (grep = 0). O texto actual (`index.html`, `#jesus-deus`, l. 12164) diz apenas que Josefo "menciona Jesus e a sua condenação nas *Antiguidades Judaicas*" — ambíguo ao ponto do erro: em XX,9 o condenado é **Tiago**, não Jesus; e as Fontes (l. 12225) apresentam XVIII,3 e XX,9 com o mesmo peso. Consenso: o *Testimonium Flavianum* (XVIII,3) chegou com interpolações cristãs prováveis (CONTROVERSA); a menção a Tiago (XX,9) é considerada sólida (DOCUMENTADA) (Agentes 1/2). Redacções exactas de corpo e Fontes no Anexo.

**Pré-condição técnica (Agente 6).** 6 dos 9 itens vivem em duas cópias publicadas (hub + satélite), o item 1 em hub + `novenas.html`, os itens 4 e 9 só no hub. Cada correcção tem de ser editada **em todas as cópias do repo**, ou nasce uma divergência nova do tipo Bonifácio. Editar o `index.html` do repo à mão é hoje seguro e é a prática corrente do vigia diário; **o inverso é que é perigoso**: correr o `split.py` agora regeneraria hub e satélites a partir da exportação de 3/dez e apagaria silenciosamente o conteúdo de 2–4/dez que só existe no repo. As três cópias do hub **já divergem** (md5 todos diferentes).

## VIABILIDADE

**Viável com condições** — as condições são as da Recomendação: anexo de redacções exactas, execução em todas as cópias do repo com registo por correcção, pipeline congelado, item 1 primeiro. Esforço: ~1 sessão editorial, como a auditoria previu. Sem escrita nova de fundo (a reescrita do item 9 são duas frases delimitadas).

## BENEFÍCIOS

- Elimina **todas** as contradições internas hoje públicas do acervo (Bonifácio, cronologia, Antífonas contra as próprias Fontes, *In Plurimis* contra a própria nota ao documento).
- Remove dois erros factuais de maior exposição (superlativo falso do Pantocrator, repetido 2×; "quase mil anos" do Templo) e um erro litúrgico **sazonal**: as Antífonas do Ó rezam-se de 17 a 23 de dezembro — a data errada estaria no ar exactamente nas semanas em que o leitor a usa.
- Sobe a marcação epistémica nos pontos de maior exposição (Sebastião, Josefo) ao padrão que o resto do site já pratica.
- O registo por correcção (string antiga → nova, por ficheiro) torna mecânica qualquer portação futura na Fase 1 — o trabalho não se perde qualquer que seja a decisão de fonte única.

## RISCOS E DESVANTAGENS

- **Risco principal — divergência nova:** corrigir uma cópia só deixa a contradição pública na outra URL (a satélite tem canonical próprio e é a versão que o leitor móvel lê). Mitigado pela tabela de ficheiros do Agente 6 e pelo registo.
- **Risco de execução pelo texto do §5 sem este parecer:** o item 7 seria procurado no sítio errado e o item 1 poderia ser "corrigido" também onde está certo. Mitigado pelo Anexo.
- **Custo duplicado:** cada edição é feita 2× (item 1: 2 ficheiros, 1 frase em cada). É o preço conhecido da arquitectura actual; adiar não o reduz, só o transfere.
- **Item 3 em aberto:** se o proprietário não decidir já a harmonização, a divergência cronológica continua pública — é o custo aceite de tratar uma escolha editorial como escolha.

## ALTERNATIVAS

- **(ii) Esperar pela decisão de fonte única da Fase 1 e corrigir uma só vez.** Custo zero de duplicação; mas a Fase 1 depende de decisão do proprietário sem data, e os erros — incluindo o sazonal do item 1 — ficariam no ar por tempo indefinido. O Agente 6 recomenda contra.
- **Aprovar os 9 em bloco pelo texto do §5, sem anexo.** Rejeitada pela equipa: os itens 2, 5, 6 e 9 deixam a frase final em aberto, o 7 indica a localização errada e o 3 embute uma escolha — aprovar assim delega decisões editoriais ao executor.
- **Aprovar item a item, os 9.** Escrutínio máximo, mas multiplica sessões sem acrescentar julgamento: em 8 itens o trabalho de verificação já está feito e fechado neste parecer.

## RECOMENDAÇÃO DA EQUIPE

1. **Aprovar os itens 1, 2, 4, 5, 6, 7, 8 e 9 num só bloco**, condicionado a: (a) execução **exactamente** pelas redacções do Anexo; (b) edição em **todas as cópias do repo** conforme a tabela do Agente 6, com registo de alterações por correcção (ficheiro, texto antigo, texto novo, data, agente); (c) **`split.py` congelado** até à decisão de fonte única da Fase 1 — o `index.html` do repo é, de facto, a fonte viva do hub até lá; nunca editar o `pacote/` nem a exportação em `your_files/`; (d) **item 1 primeiro** (sazonal: antes de 17 de dezembro).
2. **Decidir o item 3 em separado**, com a formulação recomendada pela equipa: intervalo único etiquetado nos três loci — "Abraão, c. 2000–1800 a.C. (cronologia tradicional, aproximada)"; Êxodo apresentado como séc. XIII a.C./c. 1250 (datação baixa) com a datação tradicional alta (c. 1446 a.C.) registada e a etiqueta ESTIMADA/CONTROVERSA. Sem vencedor único.

## DECISÃO PENDENTE

Do proprietário, duas decisões:
- **(A)** Autorizar a execução do bloco de 8 itens (1, 2, 4, 5, 6, 7, 8, 9) nas condições da Recomendação — incluindo a publicação em produção (push na main), que pelo Protocolo §7 exige autorização específica.
- **(B)** Aprovar a harmonização cronológica do item 3 na formulação recomendada, ou indicar outra.

Nada será executado antes destas palavras.

## SUGESTÕES PROACTIVAS (§12)

**Uma, acima da barra — Agente 6, prioridade ALTA:** as três cópias do hub (`index.html` do repo, exportação em `your_files/`, saída do pipeline em `linhadafe-fase3/pacote/`) **já divergiram** (tamanhos e md5 todos diferentes), e correr o `split.py` hoje destruiria silenciosamente conteúdo publicado a 2–4/dez que só existe no repo. A auditoria (P9) avisava que a fonte vive fora do repo, mas não registava esta divergência já consumada. Recomendação: adoptar já, como regra da casa até à Fase 1, "pipeline congelado; o `index.html` do repo é a fonte viva do hub" — regra já incorporada como condição (c) do bloco acima. **Das restantes frentes (Agentes 1, 2, 3 e 4): nenhuma sugestão nova acima da barra nesta ronda** — os achados adicionais da verificação (terceiro locus do item 3, terceira cópia do item 1, armadilhas de âmbito dos itens 1 e 8, ambiguidade do item 9) pertencem ao âmbito da própria Fase 0 e entraram como precisão deste parecer.

---

## ANEXO — REDACÇÕES EXACTAS (texto actual → texto aprovado para execução)

**Item 1** — só a frase do corpo de `#advento`, em `index.html` E `novenas.html`:
- «De **17 a 24 de dezembro**, o olhar volta-se para Belém…» → «De **17 a 23 de dezembro**, o olhar volta-se para Belém…»
- **NÃO tocar:** nas Fontes da mesma secção, «os dias 17 a 24 de dezembro são de preparação imediata» (correcto).

**Item 2** — nas duas cópias da Linha do Tempo (`linha-do-tempo.html`; `index.html`):
- «José Bonifácio de Andrada e Silva — o Patriarca da Independência — apresenta à Assembleia Constituinte a proposta de abolir gradualmente o tráfico e a escravidão. A proposta não passa; mas fica plantada, como uma semente.» → «Um ano depois da Independência (1822), José Bonifácio de Andrada e Silva — o Patriarca da Independência — **escreve a *Representação sobre a escravatura*, propondo abolir gradualmente o tráfico e a escravidão — mas a Assembleia é dissolvida a 12 de novembro de 1823, antes de a Representação ser apresentada. O texto só é publicado em Paris, em 1825**; mas a semente fica plantada.»
- O título do marco («Bonifácio propõe o fim da escravidão») pode ficar: propor por escrito é propor.

**Item 4** — só `index.html`, duas substituições distintas:
- `#cristo`: «…no Sinai — **um dos ícones em painel de Cristo mais antigos que sobreviveram**.»
- `#jesus-deus`: «…no Sinai: **um dos ícones em painel de Cristo mais antigos que sobreviveram**, Rei e Juiz de todas as coisas.»

**Item 5** — `linha-do-tempo.html` e `index.html`:
- «…a casa de Deus no meio do seu povo — **o centro do culto de Israel por quase mil anos**» → «…a casa de Deus no meio do seu povo — **o centro do culto de Israel por cerca de 370 anos, até ser destruído pelos babilónios em 586 a.C.**»

**Item 6** — título e Fontes, em `d-sebastiao.html` e `index.html`:
- Título: «Canudos — o rei na boca do sertão **(arraial fundado em 1893; guerra de 1896–1897)**»
- Fontes: «Canudos, Bahia **(fundação do arraial, 1893; guerra, 1896–1897)**»

**Item 7** — só a frase de fecho («Em uma frase para guardar»), em `escravidao.html` e `index.html`:
- «e Roma saudou a abolição oito dias antes da Lei Áurea» → «**e Roma, oito dias antes da Lei Áurea, registou as alforrias já feitas no Brasil e exortou os bispos a promoverem a abolição completa**»
- **NÃO tocar:** o parágrafo da l. 1169 de `escravidao.html` (já correcto).

**Item 8** — três formulações, em `d-sebastiao.html`, `index.html` e `linha-do-tempo.html`:
- Corpo: «…sepultado no mosteiro dos Jerónimos, em Lisboa — mas **a sua identificação foi contestada desde o início e nunca ficou assente**.»
- Fontes: «o corpo sepultado nos Jerónimos em 1582, **cuja identificação foi contestada e nunca ficou assente**»
- Marco da Linha do Tempo: «e **o corpo, cuja identificação foi contestada, nunca ficou assente**.»

**Item 9** — só `index.html`, secção `#jesus-deus` (reescrita):
- Corpo: «…e **Flávio Josefo**, historiador judeu, regista nas *Antiguidades Judaicas* (XX,9) a condenação de **Tiago, "irmão de Jesus, chamado Cristo"** — menção breve e considerada sólida. A passagem longa sobre Jesus (XVIII,3, o chamado *Testimonium Flavianum*) chegou até nós com prováveis interpolações cristãs e é, por isso, **controversa**.»
- Fontes: «Flávio Josefo, *Antiguidades Judaicas*, **XX,9 (Tiago, "irmão de Jesus, chamado Cristo" — menção considerada sólida) e XVIII,3 (o *Testimonium Flavianum* — texto controverso, com interpolações prováveis)**.»

**Item 3 (decisão separada — formulação recomendada, não incluída no bloco):**
- `eras` e Fontes de `#judaismo`: «Abraão, **c. 2000–1800 a.C.** (cronologia tradicional, aproximada)»
- Êxodo: manter o marco «c. 1250 a.C.» da Linha do Tempo; em `eras`, etiquetar o bloco com «data tradicional, aproximada» e registar a datação alta (c. 1446 a.C.) como alternativa tradicional — etiquetas: Patriarcas TRADICIONAL/ESTIMADA; Êxodo ESTIMADA/CONTROVERSA.

— Diretor-Geral (Agente 0), Equipa A Linha da Fé · Parecer emitido em 4/dez/2026, Etapa A concluída. Aguarda a Etapa B (aprovação) do proprietário.
