<p align="center">
  <img src="docs/capa.png" alt="Página de links da Pulo Tech aberta em um computador e em um celular" width="100%">
</p>

<h1 align="center">Página de links da Pulo Tech</h1>

<p align="center">
  O cartão de visita digital da <a href="https://www.instagram.com/pulo_tech/">Pulo Tech</a>: a pessoa escolhe o que quer resolver<br>e a conversa no WhatsApp já começa com a mensagem pronta.
</p>

<p align="center">
  <a href="https://links.pulotech.com.br/"><b>links.pulotech.com.br →</b></a>
</p>

<p align="center">
  <img alt="HTML, CSS e JavaScript puros" src="https://img.shields.io/badge/HTML%20%C2%B7%20CSS%20%C2%B7%20JS-puros-1C1410?labelColor=FF7A2F">
  <img alt="Nenhuma dependência" src="https://img.shields.io/badge/depend%C3%AAncias-0-1C1410?labelColor=FF7A2F">
  <img alt="Lighthouse: desempenho 96 no celular e 100 no computador" src="https://img.shields.io/badge/desempenho-96%20a%20100-1C1410?labelColor=FF7A2F">
  <img alt="Lighthouse: acessibilidade 100" src="https://img.shields.io/badge/acessibilidade-100-1C1410?labelColor=FF7A2F">
</p>

## Em movimento

<p align="center">
  <img src="docs/demo-computador.gif" alt="No computador, os olhos do gato e os ícones acompanham o mouse, os botões se enchem de laranja e a lista de assuntos do WhatsApp se abre" width="100%">
</p>

<table>
  <tr>
    <td width="34%"><img src="docs/demo-celular.gif" alt="No celular, a lista de assuntos abre por cima da página e fecha com um toque"></td>
    <td width="33%"><img src="docs/celular.png" alt="Tela inicial no celular, com os botões de WhatsApp, e-mail, Instagram e Facebook"></td>
    <td width="33%"><img src="docs/celular-assuntos.png" alt="Lista de assuntos do WhatsApp aberta no celular"></td>
  </tr>
</table>

Vídeos em alta: [computador](docs/demo-computador.mp4) · [celular](docs/demo-celular.mp4)

## O que ela faz

- **Começa a conversa pela pessoa.** São sete assuntos. Cada um abre o WhatsApp ou o e-mail com um texto próprio, pronto para enviar.
- **Cabe em uma tela.** Do celular pequeno ao monitor grande, em pé ou deitado, nada rola.
- **Tem personalidade.** O gato muda de expressão e acompanha o mouse, e os ícones reagem quando ele chega perto.
- **Funciona para todo mundo.** Teclado, zoom de 400%, letras em dobro, botão de pausa e respeito a quem prefere menos movimento.
- **Não rastreia ninguém.** Sem cookies, sem contador de visitas e sem código carregado de outros sites.

## Resultados

Medidos com o Lighthouse na página publicada, em 31/12/2026. O desempenho varia um pouco a cada medição.

| | Celular | Computador |
|---|:---:|:---:|
| Desempenho | **96** | **100** |
| Acessibilidade | **100** | **100** |
| Boas práticas | **100** | **100** |
| SEO | **100** | **100** |
| Conteúdo principal visível | 2,3 s | 0,6 s |
| Mudança de layout (CLS) | 0 | 0 |

Também passou sem falhas no axe-core, em 330 tamanhos de tela sem rolagem nem palavra quebrada e com zoom de até 400%.

## Como foi feita

**Um arquivo só.** Estilo, script, ícones e fontes ficam dentro do [`index.html`](index.html). As fontes trazem apenas os caracteres do português.

**Medidas pela altura da janela.** Botões, espaços e o gato são calculados a partir da altura disponível. A rolagem só volta quando a pessoa amplia as letras ou o zoom, para nada ficar cortado.

**Listas nativas.** Os assuntos usam `<details>`, que abre e fecha sem JavaScript. Se o script falhar, todos os links continuam funcionando.

**Só roda o que foi conferido.** O [`preparar.py`](preparar.py) calcula a impressão digital do script e do estilo e grava a política de segurança em `publicar/_headers`. Qualquer código diferente é bloqueado pelo navegador.

## Estrutura

```text
├── index.html             a página, onde se edita
├── og.png                 imagem ao compartilhar o link
├── apple-touch-icon.png   ícone na tela inicial do iPhone
├── robots.txt             orientação para os buscadores
├── sitemap.xml            endereço da página para os buscadores
├── preparar.py            monta a pasta publicar
├── publicar/              o que vai para o ar (gerada, não editar)
└── docs/                  imagens e vídeos deste README
```

## Como rodar

Abra o `index.html` no navegador. Não precisa instalar nada.

Depois de mudar a página, gere de novo a pasta que vai para o ar (Python 3, sem bibliotecas extras):

```bash
python preparar.py
```

## Publicação

A página está no Railway, como **Website** (arquivos estáticos). Para enviar uma versão nova, com a [CLI do Railway](https://docs.railway.com/guides/cli) conectada ao projeto:

```bash
python preparar.py
cd publicar
railway up --website
```

Em outra hospedagem, confira se ela lê o arquivo `_headers`: é dele que vêm as proteções.

## Direitos

© 2026 Pulo Tech. Todos os direitos reservados. O código está público para consulta. O nome, o logo e o gato são da marca e não podem ser reutilizados.

As fontes [Outfit](https://fonts.google.com/specimen/Outfit) e [Manrope](https://fonts.google.com/specimen/Manrope) seguem a [SIL Open Font License 1.1](https://openfontlicense.org/).

---

<p align="center">
  <b>Pulo Tech</b> · Recife e Região Metropolitana<br>
  <a href="https://wa.me/5581991065246?text=Ol%C3%A1!%20Vim%20pelo%20GitHub%20da%20Pulo%20Tech.">WhatsApp</a> · <a href="https://www.instagram.com/pulo_tech/">Instagram</a> · <a href="https://www.facebook.com/pulotech">Facebook</a> · <a href="mailto:administrativo@pulotech.com.br">E-mail</a>
</p>
