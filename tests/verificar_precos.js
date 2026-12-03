// Confere os preços do site (index.html) com o texto do cardápio em PDF.
//
// Uso:
//   pdftotext -layout CARDAPIO.pdf cardapio.txt   (pdftotext vem do Poppler)
//   node tests/verificar_precos.js cardapio.txt
//
// Compara quantas vezes cada valor em R$ aparece no PDF e no site.
// Linhas com "taxa" são ignoradas (taxa de embalagem).
const fs = require('fs');
const path = require('path');

const txtPath = process.argv[2];
if (!txtPath) {
  console.error('Informe o arquivo de texto do cardápio: node tests/verificar_precos.js cardapio.txt');
  process.exit(2);
}

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const src = html.slice(html.indexOf('const AC_PEIXE'), html.indexOf('const brl'));
const MENU = new Function(src + ';return MENU;')();

const site = [];
for (const g of MENU) {
  if (g.pp) g.pp.forEach(([, ps]) => ps.forEach(v => site.push(v)));
  if (g.it) g.it.forEach(it => site.push(it[it.length - 1]));
  if (g.subs) g.subs.forEach(([, its]) => its.forEach(it => site.push(it[it.length - 1])));
}
const numeros = site.filter(v => typeof v === 'number');

const linhas = fs.readFileSync(txtPath, 'utf8').split('\n').filter(l => !/taxa/i.test(l));
const pdf = [];
linhas.forEach((linha, i) => {
  for (const m of linha.matchAll(/R\$\s*([\d.]+),(\d\d)/g)) pdf.push(+m[1].replace('.', ''));
  // às vezes o "R$" fica no fim de uma linha e o valor aparece sozinho
  // em uma das linhas seguintes (quando o nome do item quebra em duas linhas)
  if (/R\$\s*$/.test(linha)) {
    for (let j = i + 1; j <= i + 3 && j < linhas.length; j++) {
      const m = linhas[j].match(/^\s*([\d.]+),(\d\d)\s*$/);
      if (m) { pdf.push(+m[1].replace('.', '')); break; }
    }
  }
});

const contar = a => a.reduce((m, x) => (m[x] = (m[x] || 0) + 1, m), {});
const cs = contar(numeros);
const cp = contar(pdf);
const chaves = [...new Set([...Object.keys(cs), ...Object.keys(cp)])].sort((a, b) => a - b);

let ok = true;
for (const k of chaves) {
  if (cs[k] !== cp[k]) {
    ok = false;
    console.log(`Diferença em R$ ${k}: site ${cs[k] || 0}, PDF ${cp[k] || 0}`);
  }
}
console.log(`Itens com preço no site: ${numeros.length}; itens "Consultar": ${site.length - numeros.length}`);
console.log(ok ? 'OK: todos os preços batem com o PDF.' : 'ATENÇÃO: há diferenças, confira acima.');
process.exit(ok ? 0 : 1);
