# Worker liga-home ANTES da troca (12/12/2026)
Versão na Cloudflare: 09942c03 (dá para voltar em Workers > liga-home > Implantações > Reverter).
Formato service worker. Lia https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/liga/index.html
com cache de 300 s; "/" e "/index.html" serviam esse arquivo (502 "Site temporariamente indisponivel." se falhar),
"/robots.txt" respondia "User-agent: *\nAllow: /", e qualquer outra URL fazia 301 para "/".
O site antigo continua em liga/index.html (e cópia em liga-antigo/).
