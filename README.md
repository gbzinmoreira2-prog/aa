# AA Color Match — Reference Color V1

Aplicativo desktop em Python para analisar uma foto de referência e gerar um LUT 3D `.cube` para uso no DaVinci Resolve.

## O que a V1 faz

- Seleciona JPG, JPEG, PNG, TIFF ou WEBP.
- Mostra uma prévia da referência.
- Permite controlar a intensidade do look de 0 a 100%.
- Analisa balanço de branco, contraste, luminância e saturação de forma conservadora.
- Gera LUT 3D `33x33x33` compatível com o fluxo de LUTs do DaVinci Resolve.

> Importante: esta V1 é um **gerador de LUT**, não um plugin nativo `.drfx`. A integração direta com o DaVinci será a próxima etapa.

## Rodar no Windows

1. Instale Python 3.11 ou mais recente.
2. Abra um terminal na pasta do projeto.
3. Execute:

```bat
python -m pip install -r requirements.txt
python app.py
```

## Gerar executável `.exe`

Execute:

```bat
build_windows.bat
```

O executável será criado em `dist\\AA-Color-Match\\AA-Color-Match.exe`.

## Uso no DaVinci Resolve

1. Abra o AA Color Match.
2. Selecione a foto cujo look você quer usar como referência.
3. Ajuste a intensidade.
4. Clique em **GERAR LUT .CUBE**.
5. No DaVinci Resolve, abra o gerenciamento de LUTs, localize a pasta de LUTs e copie o `.cube` para ela.
6. Atualize/recarregue as LUTs e aplique o LUT em um node.

## Próxima versão

A próxima etapa é integrar o AA diretamente ao DaVinci Resolve para criar/aplicar o node automaticamente, além de melhorar o color matching para aproximar tonalidade de pele, sombras, médios e highlights da referência.
