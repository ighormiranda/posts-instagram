# Site da Liga do Marketing

- `index.html`: fonte de ligadomarketing.com (home, serviços e heróis numa página só).
- `superagentes.html`: fonte de superagentes.ligadomarketing.com.
- `og.html`: molde das imagens de compartilhamento (1200x630) em `liga-site/img/og-*.jpg`.
- Perfil Pronto: página pronta na branch `claude/perfil-pronto`, fora do ar até confirmar a entrega.

- `liga-site/fonts/` e `superagentes-site/fonts/`: Barlow servida por nós (só caracteres do português). O Pixel entra no primeiro toque ou 8 s depois (ver `PIXEL` no build.py).
- `imagens.py`: cria as versões leves das artes (rodar só quando entrar arte nova).
- `liga-site/404.html` e `liga-site/privacidade/`: páginas editadas direto.
- Formulário do diagnóstico: só aparece quando o Worker tem `GHL_TOKEN` e `GHL_LOCATION` (ver `cloudflare/liga-home-worker.js`). Teste do Worker: `node cloudflare/teste-worker.js`.

Gerar os arquivos publicados:

    NODE_PATH=/opt/node22/lib/node_modules python3 ferramentas/site-liga/build.py

O que entra na `main` em `liga-site/` ou `superagentes-site/` vai ao ar em cerca de 5 minutos. Só com o OK do Ighor.

## Páginas de texto
`paginas.py` tem /sobre/, /resultados/ e /criacao-de-sites/. O build.py gera as três junto com o resto, mantém a data antiga de quem não mudou e põe no sitemap toda pasta de liga-site/ (blog e perfil-pronto incluídos), com a data do último commit. Só entra número público, com a origem ao lado.

## Blog (ligadomarketing.com/blog/)

- `blog/artigos/{endereco}.html`: um arquivo por artigo. O comentário JSON do topo traz título, busca, descrição, herói, cor, dúvidas e fontes.
- `blog/base.css`, `blog/blog.js`: visual e a conta de vendas.
- Artigo com herói novo: rodar `python3 ferramentas/site-liga/blog/imagens.py` antes.
- Gerar: `python3 ferramentas/site-liga/blog/build.py`. Prévia numa página só: acrescente `--previa PASTA`.
- O sitemap é do `build.py` do site, que inclui os artigos sozinho.
