# Armor 3 Academy: fonte editável

Cada parte do site existe uma vez só, em `src/`. O `build.js` monta as páginas nos três idiomas e grava tudo em `dist/`. Nunca edite `dist/`: ela é apagada e refeita a cada build.

## Como usar

Só precisa do Node 20 ou mais novo. Não há nada para instalar.

    npm run dev          # abre em http://localhost:8080 e refaz a cada mudança (recarregue a página)
    npm run build        # prévia: noindex, formulários desligados
    npm run lancamento   # site oficial: indexável, formulários para contact@armor3academy.org

Para publicar por ZIP, rode `npm run lancamento` e compacte o conteúdo de `dist/`, com o `index.html` na raiz do ZIP. Se o Netlify fizer o build, o comando é `npm run lancamento` e a pasta publicada é `dist`.

## Onde fica cada coisa

| O que mudar | Arquivo |
|---|---|
| Header (logo, botão, estrutura) | `src/header.html` |
| Menu do topo, idiomas e menu do celular | `src/js/componentes/header.js` |
| Itens e ordem do menu, endereço de cada página | `src/js/base/rotas.js` |
| Rodapé | `src/js/componentes/rodape.js` |
| Textos das páginas, por idioma | `src/conteudo/textos/en.js`, `es.js`, `pt.js` |
| Rótulos da biblioteca e dos perfis | `src/conteudo/textos/rotulos.js` |
| Artigos, um arquivo por artigo | `src/conteudo/artigos/` |
| Pessoas, um arquivo por pessoa | `src/conteudo/pessoas/` |
| Montagem de cada página | `src/js/paginas.js` |
| Formulários (campos) | `src/js/componentes/blocos.js` |
| Endereço oficial e redes sociais | `src/js/base/config.js` |
| Estrutura do HTML e metadados | `src/modelo.html` |
| Imagens, fontes e logos | `publico/assets/` |

## Identidade visual

- As cores, o fundo grafite e o vidro estão em `src/estilos/12-identidade-portal-ia.css`. Os arquivos de estilo entram em ordem numérica, e esse vem por último de propósito: ele vale sobre os outros.
- As ondas do fundo estão em `src/js/navegador/ondas.js`.
- Para manter a identidade, use as classes e variáveis que já existem (`--green`, `--brass`, `.card`, `.btn`) em vez de criar cores novas.

## Tarefas comuns

**Novo artigo.** Copie um arquivo de `artigos/`, troque `id`, `slug`, `author`, `upd` e os textos nos três idiomas. A ordem na biblioteca é a dos nomes dos arquivos. `hold:1` segura o artigo: ele aparece na prévia e fica fora do lançamento. Os artigos de crédito e de golpes estão assim hoje.

**Nova pessoa.** Copie um arquivo de `pessoas/`. Quem ainda não tem bio aparece com as iniciais e sem página própria. `pending:1` deixa a pessoa fora do lançamento.

**Nova página.** Acrescente a rota em `rotas.js`, os textos em `en.js`, `es.js` e `pt.js` (incluindo o nome em `nav`) e a montagem em `paginas.js`. Para aparecer no menu, inclua o `id` em `NAV`.

**Área do aluno e cursos.** Tudo o que está em `src/` e `publico/` vira arquivo público e pode ser lido por qualquer pessoa, mesmo sem link. O conteúdo dos cursos deve ficar fora daqui e ser entregue por uma função no servidor, depois de conferir o login. Chave de API também nunca entra nesta pasta.
