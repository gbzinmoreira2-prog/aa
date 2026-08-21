# Reference Color

Ferramenta experimental para criar um look de cor a partir de uma imagem de referência e gerar um LUT `.cube` para uso no DaVinci Resolve.

## Primeira versão (MVP)

- Interface gráfica simples.
- Seleção de foto de referência JPG/PNG.
- Análise estatística da imagem.
- Geração de LUT 3D `.cube`.
- Controle de intensidade do look.
- O LUT é compatível com o DaVinci Resolve e pode ser importado pela área de LUTs.

## Como usar

```bash
pip install -r requirements.txt
python app.py
```

Depois selecione uma foto e clique em **Gerar LUT**.

> Esta primeira versão é um motor de look baseado em transferência de cor. Ela não tenta reproduzir a iluminação física da foto de referência. A próxima etapa será adicionar máscaras de pele, análise de luminância e matching mais avançado.

## Estrutura

- `app.py` — interface gráfica.
- `color_match.py` — análise e transformação de cores.
- `cube.py` — escrita do arquivo LUT `.cube`.
- `requirements.txt` — dependências.

## Status

🚧 MVP em desenvolvimento.
