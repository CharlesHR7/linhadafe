# Diário da Equipa — Linha da Fé

Registo corrente das sessões da equipa permanente. O Diretor-Geral (Agente 0) consolida; só decisões, problemas e aprovações sobem ao proprietário.

## 2026-12-04 (sexta-feira) — Tarefa atribuída para segunda-feira 7/dez: favicon
- **Origem:** achado do proprietário (captura de ecrã dos resultados do Google: globo genérico em vez do favicon do site).
- **Diagnóstico (verificado ao vivo por Muse; confirmado):** favicon só existe como URIs `data:` inline; `/favicon.ico` devolve 404 (via 308 para www); sem ficheiro na raiz do repo. O Google não usa ícones `data:` — daí o globo.
- **Decisão do proprietário:** "Deixa para a equipa na segunda-feira."
- **Atribuição:** Agente 6 (Arquiteto Digital/Web/SEO), sessão semanal de segunda-feira 7/dez/2026, com consolidação do Agente 0. Âmbito completo registado em `auditoria/registo-decisoes.md` (entrada de 2026-12-04, "Favicon invisível no Google").
- **Critério de fecho:** ficheiros reais na raiz (favicon.ico, PNGs incl. 48×48, apple-touch-icon, SVG), links de todas as páginas apontados aos URLs reais, verificação servida 200 em `/favicon.ico`; avisar que o Google actualiza só na próxima indexação.
