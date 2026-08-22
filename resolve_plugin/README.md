# AA Color Match — integração com DaVinci Resolve

A integração atual usa a API de scripting do Resolve para aplicar um LUT `.cube` ao node selecionado.

## Fluxo

1. Abra o `app.py` e escolha uma foto de referência.
2. Gere `AA_ReferenceColor.cube`.
3. No DaVinci Resolve, abra a página **Color** e selecione o clipe.
4. Coloque o `.cube` em uma pasta de LUT configurada no Resolve e atualize a lista de LUTs.
5. Execute `resolve_apply.py` pelo ambiente de scripting do Resolve.
6. O script tenta aplicar o LUT ao node 1.

## Próxima etapa

A integração poderá evoluir para uma janela dentro do Resolve e criação automática de nodes, mantendo a geração do LUT como motor de matching.
