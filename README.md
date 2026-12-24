# MicroArome

Apresentação de portfólio da proposta conceitual MicroArome, de Michaela Galbiati, relacionada à microbiologia industrial, aromas frutais e ao aproveitamento de resíduos agroindustriais.

O site não representa produto comercial, resultado experimental, orientação de saúde ou protocolo de laboratório. A referência de estudo está vinculada ao artigo indicado no projeto original; não constitui validação da hipótese apresentada.

## Experiência

- Página institucional responsiva, com navegação pelas cinco seções do conceito original.
- Conteúdo contextualizado, separando proposta de pesquisa e evidência.
- Perguntas em elementos nativos de expansão, acessíveis pelo teclado.
- Sem formulário, envio de dados, rastreamento ou dependência JavaScript.

## Executar

Requer Python 3:

```bash
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

Acesse http://localhost:8000.

## Estrutura

- `index.html`: conteúdo semântico da apresentação.
- `portfolio.css`: layout e identidade visual responsivos.
- `scripts/build.py`: gera `dist/`, apenas com os arquivos necessários à página.
- `tests/smoke.py`: valida navegação, imagens, responsividade e funcionamento dos elementos interativos em Chromium.

Arquivos históricos de Sass, jQuery, Bootstrap e imagens não utilizadas continuam preservados no repositório, sem fazer parte do artefato.

## Testar

Com o servidor em execução:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

Opcionalmente defina `BASE_URL` ou `CHROMIUM_PATH` para a URL e o navegador instalados localmente.

## Licença

Código sob [MIT](LICENSE). Imagens originais preservadas no repositório, identificadas nos nomes dos arquivos como fotos Pexels de Quang Nguyen Vinh (2135677) e Pixabay (59999). Materiais de terceiros permanecem sujeitos às respectivas condições de uso.
