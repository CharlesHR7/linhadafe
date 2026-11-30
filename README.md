# A Linha da Fé — linhadafe.com

Site estático + uma função serverless (`api/contato.js`, Fale Conosco via Resend).
Modelo igual ao do Hangar 101: **push neste repositório = deploy na Vercel**.

## Estrutura
- `index.html` — a home (site inteiro, exportação do artefato; NÃO editar à mão —
  regenerar pelo pipeline `~/workspace/linhadafe-fase3/split.py` e recopiar)
- `jesuitas-brasil.html`, `d-sebastiao.html`, `escravidao.html`, `linha-do-tempo.html` — Fase 3
- `assets/` — imagens/favicons das páginas da Fase 3
- `sitemap.xml` — 5 URLs
- `api/contato.js` — Fale Conosco (substitui o Netlify Forms)
- `vercel.json` — `cleanUrls` (URLs sem `.html`)

## Pendências da migração (manhã de 30/nov/2026, com o Charles)
Ver `MIGRACAO-STATUS.md`.
