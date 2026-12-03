# Restaurante A Traíra: site institucional e cardápio digital

Site do **Restaurante A Traíra**, restaurante familiar de Aliança, na Mata Norte de Pernambuco, fundado em 1983. A casa é conhecida pela traíra preparada com a retirada de aproximadamente 99% das espinhas.

Este projeto foi desenvolvido na disciplina **Atividades Práticas Interdisciplinares de Extensão IV**, do curso de Bacharelado em Ciência da Computação do Centro Universitário Maurício de Nassau (UNINASSAU), em Recife, no semestre 2026.2.

- **Discente:** Felipe Alves Correia Guizzi
- **Professor responsável:** Marlon Silva Ferreira
- **Parceiro e beneficiário:** Restaurante A Traíra, Rua 8, nº 38, Vila da Cohab, Aliança-PE

## O que o site tem

| Página | Conteúdo |
|---|---|
| Início | Logo, chamada principal, aviso da promoção do dia, pratos de destaque, endereço e pagamento |
| Cardápio | 9 seções e 141 preços, busca por palavras, preços para 1 a 5 pessoas e atalhos por seção |
| História | Linha do tempo e texto sobre a casa desde 1983 |
| Contato | WhatsApp, endereço com link para o Google Maps, Instagram, horário e formas de pagamento |

Outros recursos:

- Botões de pedido pelo WhatsApp com mensagem pronta.
- Layout feito primeiro para celular, que também se adapta a tablet e computador, nos modos claro e escuro.
- Dados estruturados do Schema.org (`Restaurant`) para buscadores e imagem de compartilhamento para redes sociais (Open Graph).
- Boas práticas de acessibilidade: contraste, textos alternativos, foco visível e áreas de toque amplas.
- O site não tem formulários e não coleta dados pessoais dos visitantes.

## Tecnologias

HTML, CSS e JavaScript, sem frameworks e sem etapa de build. O site é estático: o `index.html` contém as quatro páginas, e a navegação entre elas usa âncoras (`#inicio`, `#cardapio`, `#historia`, `#contato`). Por isso a hospedagem pode ser gratuita, sem servidor nem banco de dados.

## Estrutura

```
index.html            site completo (HTML, CSS e JavaScript)
404.html              página de "não encontrado"
img/                  logo, fotos, ícones e imagem de compartilhamento
robots.txt            orientação para buscadores
sitemap.xml           mapa do site para buscadores
netlify.toml          cache das imagens na Netlify
tests/
  testes_navegador.py testes automatizados em navegador (Playwright)
  verificar_precos.js confere os preços do site com o cardápio em PDF
```

## Guia de publicação na Netlify

**Opção 1: arrastar a pasta (mais simples)**

1. Baixe este repositório: botão verde **Code** e depois **Download ZIP**. Descompacte o arquivo.
2. Entre em [app.netlify.com](https://app.netlify.com) com a conta do restaurante.
3. Abra [app.netlify.com/drop](https://app.netlify.com/drop) e arraste a pasta descompactada, a que tem o `index.html` dentro.
4. Em **Project configuration**, troque o nome do projeto para `restauranteatraira`. O site fica em `https://restauranteatraira.netlify.app`.

**Opção 2: ligar a Netlify a este repositório (atualiza sozinho)**

1. Na Netlify, clique em **Add new project** e depois em **Import an existing project**, e escolha o GitHub.
2. Selecione este repositório. Deixe o comando de build vazio e a pasta de publicação como a raiz (`.`).
3. A partir daí, cada alteração enviada ao GitHub é publicada automaticamente.

Se o nome `restauranteatraira` não estiver disponível, troque o endereço `https://restauranteatraira.netlify.app` nos arquivos `index.html` (metatags e dados estruturados no início do arquivo), `robots.txt` e `sitemap.xml`.

## Guia de atualização do conteúdo

Todas as informações que mudam com o tempo ficam no início do `<script>`, perto do fim do `index.html`. Dá para editar pelo próprio GitHub: abra o arquivo, clique no lápis (**Edit**), faça a mudança e clique em **Commit changes**.

**Horário de funcionamento.** Procure `const HORARIOS = null;` e troque pela lista de horários:

```js
const HORARIOS = [
  ["Segunda", "Fechado"],
  ["Terça a sexta", "11h às 15h"],
  ["Sábado e domingo", "11h às 16h"]
];
```

Enquanto estiver `null`, o site pede para o cliente confirmar o horário pelo WhatsApp.

**Preços e pratos.** Procure `const MENU=[`. Cada seção tem uma lista de itens:

- Pratos para 1 a 5 pessoas: `["Traíra assada ou ao coco",[50,90,150,190,220]]`. Os números são os preços para 1, 2, 3, 4 e 5 pessoas.
- Itens com um preço: `["Pudim",12]`.
- Itens com detalhe: `["Heineken","long neck",12]`.
- Preço a consultar: use o texto `"consultar"` no lugar do número.

**Telefone e endereço.** Use a busca do editor (Ctrl+F) por `98913-4165`, `5581989134165` ou `Rua 8` e troque todas as ocorrências.

**Fotos.** Coloque a nova foto na pasta `img/` com o mesmo nome da antiga (por exemplo, `img/traira-coco.jpg`), em JPG e com até 720 px de largura.

## Testes

```bash
# Testes em navegador: 5 larguras de tela, modos claro e escuro, busca e atalhos
pip install playwright
python -m playwright install chromium
python -m http.server 8765           # em um terminal, na raiz do repositório
python tests/testes_navegador.py     # em outro terminal

# Conferência dos preços com o cardápio em PDF (precisa do pdftotext, do Poppler)
pdftotext -layout CARDAPIO.pdf cardapio.txt
node tests/verificar_precos.js cardapio.txt
```

Resultado na entrega: 40 combinações de tela, tema e página sem erros, e os 141 preços conferidos com o PDF sem divergências.

## Créditos

Textos, cardápio, logotipo e fotos foram cedidos pelo Restaurante A Traíra para uso no site. Fontes: Abril Fatface e Montserrat (Google Fonts, licença SIL Open Font License).
