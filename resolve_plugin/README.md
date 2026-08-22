# AA Reference Color — versão integrada ao DaVinci Resolve

## Fluxo

`REFERENCE COLOR → ESCOLHER FOTO → ANALISAR → MATCH → CRIAR NODE → APPLY`

A V2 coloca a interface dentro do próprio DaVinci Resolve usando o sistema de scripting/UI. O usuário não precisa abrir o programa Python separadamente.

### Recursos da V2

- janela **AA Reference Color** dentro do Resolve;
- seleção da foto de referência;
- controle de intensidade;
- análise de RGB médio e faixa de luminância;
- geração de LUT temporário;
- criação de node no clipe selecionado;
- aplicação automática do LUT ao node;
- script de instalação para Windows.

## Instalação

Execute `install_windows.bat` ou `install_windows.ps1` como usuário normal. Depois reinicie o Resolve.

No Resolve: `Workspace > Scripts > Utility > AA Reference Color`.

Selecione um clipe na página **Color** antes de usar `MATCH + CRIAR NODE`.

## Sobre `.drfx`

`.drfx` é um pacote de efeitos/macros do Fusion. Para uma ferramenta que precisa abrir uma janela e manipular nodes da página **Color**, o formato correto é o sistema de scripting/UI do Resolve. Portanto o projeto não finge que um `.drfx` é uma extensão Color quando não é.

O repositório pode conter um pacote Fusion separado no futuro, mas a automação principal continuará sendo o script/UI do Resolve.

## Próxima evolução do motor de match

A próxima versão deve substituir o match global simples por uma análise de look mais completa: exposição, temperatura, tint, contraste, saturação, sombras, médios, highlights e distribuição de cor, permitindo criar uma árvore de nodes dedicada para o look.
