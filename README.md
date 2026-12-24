# MicroArome

Apresentação multipágina de portfólio da proposta conceitual de Michaela Galbiati, relacionada a aromas frutais, microbiologia industrial e aproveitamento de materiais agroindustriais.

O site não representa laboratório, produto comercial, resultado experimental, orientação de saúde ou protocolo técnico. A referência original é contextualizada bibliograficamente, sem reproduzir métodos ou resultados.

## Páginas e experiência

O build gera dez páginas HTML independentes, com links e acesso direto:

- `/`: apresentação e navegação do projeto.
- `/pesquisa/`: conceito e níveis de leitura.
- `/aplicacoes/`: catálogo filtrável de três contextos ilustrativos.
- `/aplicacoes/ambientes/`, `/aplicacoes/alimentos/`, `/aplicacoes/fragrancias/`: detalhes conceituais e perguntas em aberto.
- `/comparar/`: seleção de contextos e perspectivas de leitura, sem notas, resultados ou rankings.
- `/desafios/`: questões expansíveis sobre limites e responsabilidade.
- `/referencias/`: referência bibliográfica original e leitura crítica.
- `/sobre/`: autoria e escopo.

A seleção de comparação é local à sessão da aba, sem dados pessoais, envio ou armazenamento permanente. As páginas continuam legíveis sem JavaScript; apenas o filtro e comparação interativos dependem dele.

## Executar

Requer Python 3, sem dependências JavaScript:

```bash
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```

Acesse http://localhost:8000. Publique **somente** `dist/`.

## Estrutura

- `index.html`: início e template de navegação.
- `portfolio.css`: interface de dossiê conceitual com mapa visual em CSS, paleta cobalto e layouts próprios.
- `app.js`: filtro e comparação de perguntas em sessão local.
- `scripts/build.py`: exporta páginas e recursos aprovados.
- `tests/smoke.py`: valida navegação e interação em Chromium.

Arquivos históricos, imagens, bibliotecas e fontes permanecem preservados no Git, mas não integram o artefato. Nenhuma imagem de terceiros é carregada na versão atual.

## Testar

Com o servidor em execução:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/smoke.py
```

Opcionalmente defina `BASE_URL` ou `CHROMIUM_PATH`.

## Licença

Código sob [MIT](LICENSE). Materiais históricos de terceiros permanecem sujeitos às respectivas condições de uso.
