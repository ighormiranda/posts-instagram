// Gera, a partir de armor3academy/fonte/ (a única fonte do site):
//   armor3academy/index.html   prévia num arquivo só, com rotas #, para site.ligadomarketing.com/armor3academy
//   armor3academy-site/        site com páginas reais (prévia noindex, ou lançamento com --launch)
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), REPO = path.resolve(ROOT, '..');
const { montar, gerar } = require('../fonte/build.js');
const RAW = 'https://raw.githubusercontent.com/ighormiranda/posts-instagram/main/';

const { origem, paginas } = montar({ paths: false });
fs.writeFileSync(path.join(ROOT, 'index.html'), paginas[0].html
  .split(origem + '/assets/og.jpg').join(RAW + 'armor3academy/og2.jpg')
  .split('/assets/fonts/').join(RAW + 'armor3-fonts/')
  .split('/assets/brand/').join(RAW + 'armor3-brand/')
  .split('/assets/people/').join(RAW + 'armor3academy/people/') + '\n');
gerar(process.argv.includes('--launch'), path.join(REPO, 'armor3academy-site'));
