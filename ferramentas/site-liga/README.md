# Site da Liga do Marketing

- `index.html`: fonte de ligadomarketing.com (home, serviços e heróis numa página só).
- `superagentes.html`: fonte de superagentes.ligadomarketing.com.
- `og.html`: molde das imagens de compartilhamento (1200x630) em `liga-site/img/og-*.jpg`.
- Perfil Pronto: página pronta na branch `claude/perfil-pronto`, fora do ar até confirmar a entrega.

Gerar os arquivos publicados:

    NODE_PATH=/opt/node22/lib/node_modules python3 ferramentas/site-liga/build.py

O que entra na `main` em `liga-site/` ou `superagentes-site/` vai ao ar em cerca de 5 minutos. Só com o OK do Ighor.
