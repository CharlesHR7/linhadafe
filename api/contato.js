// Fale Conosco — A Linha da Fé
// Substitui o Netlify Forms: recebe o POST do formulário da home e envia a
// mensagem para charleshr7@gmail.com via Resend (API REST, sem dependências).
//
// Variáveis de ambiente (Vercel → Project → Settings → Environment Variables):
//   RESEND_API_KEY  (obrigatória) — chave da conta Resend do Charles
//   CONTATO_FROM    (opcional) — remetente verificado no Resend.
//                   Enquanto o domínio linhadafe.com não estiver verificado no
//                   Resend, usar "Linha da Fé <onboarding@resend.dev>".
//   CONTATO_TO      (opcional) — destino; padrão charleshr7@gmail.com

export default async function handler(req, res) {
  if (req.method !== "POST") {
    res.statusCode = 405;
    return res.end("Method Not Allowed");
  }

  const body = await readBody(req);
  const nome = (body.nome || "").toString().trim().slice(0, 200);
  const email = (body.email || "").toString().trim().slice(0, 200);
  const assunto = (body.assunto || "").toString().trim().slice(0, 200);
  const mensagem = (body.mensagem || "").toString().trim().slice(0, 10000);
  const honeypot = (body["bot-field"] || "").toString().trim();

  const obrigado = () => {
    res.statusCode = 303;
    res.setHeader("Location", "/#fale-conosco-obrigado");
    return res.end();
  };

  // Honeypot preenchido = robô: finge sucesso e descarta em silêncio.
  if (honeypot) return obrigado();

  if (!nome || !email || !mensagem || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    res.statusCode = 400;
    res.setHeader("Content-Type", "text/html; charset=utf-8");
    return res.end(
      "<!DOCTYPE html><html lang=\"pt-BR\"><meta charset=\"utf-8\"><title>Fale Conosco — A Linha da Fé</title>" +
        "<p>Faltou algum campo (nome, e-mail válido ou mensagem). <a href=\"/#fale-conosco\">Voltar ao formulário</a>.</p></html>"
    );
  }

  const apiKey = process.env.RESEND_API_KEY;
  if (!apiKey) {
    console.error("RESEND_API_KEY não configurada");
    res.statusCode = 500;
    res.setHeader("Content-Type", "text/html; charset=utf-8");
    return res.end(
      "<!DOCTYPE html><html lang=\"pt-BR\"><meta charset=\"utf-8\"><title>Fale Conosco — A Linha da Fé</title>" +
        "<p>O formulário está temporariamente indisponível. Tente novamente mais tarde.</p></html>"
    );
  }

  const from = process.env.CONTATO_FROM || "Linha da Fé <onboarding@resend.dev>";
  const to = process.env.CONTATO_TO || "charleshr7@gmail.com";

  const resp = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      from,
      to: [to],
      reply_to: email,
      subject: `[Linha da Fé] ${assunto || "Fale Conosco"} — ${nome}`,
      text: `Nome: ${nome}\nE-mail: ${email}\nAssunto: ${assunto || "(sem assunto)"}\n\n${mensagem}\n`,
    }),
  });

  if (!resp.ok) {
    console.error("Resend respondeu", resp.status, await resp.text());
    res.statusCode = 502;
    res.setHeader("Content-Type", "text/html; charset=utf-8");
    return res.end(
      "<!DOCTYPE html><html lang=\"pt-BR\"><meta charset=\"utf-8\"><title>Fale Conosco — A Linha da Fé</title>" +
        "<p>Não foi possível enviar agora. Tente novamente em alguns minutos.</p></html>"
    );
  }

  return obrigado();
}

function readBody(req) {
  return new Promise((resolve) => {
    const chunks = [];
    req.on("data", (c) => chunks.push(c));
    req.on("end", () => {
      const raw = Buffer.concat(chunks).toString("utf-8");
      const ct = (req.headers["content-type"] || "").toLowerCase();
      try {
        if (ct.includes("application/json")) return resolve(JSON.parse(raw || "{}"));
        return resolve(Object.fromEntries(new URLSearchParams(raw)));
      } catch {
        return resolve({});
      }
    });
    req.on("error", () => resolve({}));
  });
}
