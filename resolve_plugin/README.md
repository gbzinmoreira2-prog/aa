# AA Reference Color — integração dentro do DaVinci Resolve

## O que foi adicionado

A V2 coloca o **Reference Color** no próprio Resolve como uma janela de scripting:

`REFERENCE COLOR → ESCOLHER FOTO → ANALISAR → MATCH + CRIAR NODE`

O script cria um LUT temporário e tenta aplicá-lo automaticamente ao node criado no clipe atual.

## Instalação no Windows

Execute `install_windows.bat` e reinicie o DaVinci Resolve.

No Resolve, abra:

`Workspace > Scripts > Utility > AA Reference Color`

Selecione um clipe na página Color antes de clicar em `MATCH + CRIAR NODE`.

## Sobre `.drfx`

O formato `.drfx` é um pacote de efeitos/macros do Fusion. Ele não é o formato correto para uma ferramenta Python que abre uma janela e manipula nodes da página Color. Por isso este projeto **não cria um falso `.drfx`** que pareceria instalável, mas não executaria a automação.

A V2 usa o mecanismo de scripting/UI do próprio Resolve, que é o caminho apropriado para essa função. Podemos criar um `.drfx` separado para um efeito/macro Fusion se for útil, mas ele não substituirá a interface de automação Color.

## Requisito

A análise de imagens usa `numpy` e `Pillow`. A disponibilidade desses módulos depende do ambiente Python do Resolve; se eles não estiverem disponíveis, será necessário instalar/embutir as dependências na próxima etapa de empacotamento.
