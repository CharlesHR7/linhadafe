# Atos do proprietário — Medição «Sinais do caminho» (item 4.6, Alternativa C)
## Preparado pela equipa a 5/dez/2026 · Dois atos curtos, nas contas dele, quando ele passar pelo computador
### Estado da Fase 1: o código já está no ar (commit `2da5d11`, verificado servido nas 6 páginas). Falta só a ativação (Ato 1).

---

## ATO 1 — Ativar o Vercel Web Analytics (~1 minuto)
O script já está em todas as páginas do site, mas **inerte**: o Vercel só começa a contar depois deste clique, na conta dele.

1. Entrar em **vercel.com** e fazer login (a conta onde vive o projeto do site).
2. Abrir o projeto **linhadafe**.
3. Na barra lateral do projeto, clicar em **Analytics**.
4. Clicar no botão **Enable** (no topo da página de Analytics).
5. Pronto. As rotas de medição (`/_vercel/insights/*`) são criadas pelo Vercel; a contagem começa com as visitas seguintes.

**Notas honestas:**
- Se passarem ~24 h e o painel continuar a zeros, pode ser preciso um novo deploy para as rotas nascerem — ele avisa a equipa e nós fazemos um redeploy trivial (não é preciso ele fazer nada mais).
- Custo: **zero** no plano atual (há um teto mensal de eventos no plano gratuito; se um dia o tráfego o exceder, isso é uma decisão nova, com a equipa — não há cobrança automática silenciosa neste clique).
- Privacidade: sem cookies, sem dados pessoais, sem banner de consentimento. Nada muda visualmente no site.

## ATO 2 — Verificar o Google Search Console (~5 minutos)
O Search Console mostra **o que as pessoas pesquisam no Google quando nos encontram** — passa a constar do relatório semanal («Sinais do caminho»).

**Método recomendado pela equipa: propriedade de Domínio, verificada por registo DNS (TXT).**
Porquê: cobre de uma vez `linhadafe.com` e `www.linhadafe.com`, http e https; não toca no código do site; verificação única e permanente.

1. Entrar em **search.google.com/search-console** com a conta Google dele e fazer login.
2. Clicar em **Adicionar propriedade** (menu de propriedades, em cima à esquerda).
3. No tipo **Domínio** (a caixa da esquerda), escrever `linhadafe.com` e clicar em **Continuar**.
4. O Google mostra um **registo TXT** (uma linha começada por `google-site-verification=...`). Copiar esse valor.
5. Noutro separador, entrar no **vercel.com** → projeto/domínios: abrir **Domains** → `linhadafe.com` → **DNS Records** → **Add**: tipo **TXT**, nome/host **@** (vazio/raiz), valor = o texto copiado no passo 4. Guardar.
   - *(Se o DNS do domínio não estiver no Vercel, o mesmo registo TXT cria-se no painel onde o domínio foi registado — ele diz à equipa onde está e nós damos os cliques exactos desse painel.)*
6. Voltar ao separador do Search Console e clicar em **Verificar**. A propagação do DNS pode demorar de minutos a algumas horas; se falhar à primeira, esperar e tentar de novo — o registo fica guardado, não é preciso repetir os passos 4–5.
7. Pronto. Os dados de pesquisa levam alguns dias a aparecer; a equipa passa a lê-los para o relatório semanal (ele pode, se quiser, adicionar o acesso de leitura — não é necessário para a verificação).

**Alternativa (se o DNS for inacessível):** propriedade «Prefixo do URL» (`https://linhadafe.com/`) verificada por **etiqueta HTML** — o Google mostra uma linha `<meta ...>`; ele envia essa linha à equipa, nós colocamos-na no `<head>` das páginas (código reversível) e ele clica em **Verificar**.

---
*Atos preparados ao abrigo da decisão do proprietário de 5/dez/2026 (~11:36, Alternativa C aprovada). A equipa não executa atos nas contas do proprietário — prepara, acompanha e regista.*
