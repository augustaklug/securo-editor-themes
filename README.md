# Temas de editor para o Securo

Plugin de temas do [Securo](https://github.com/securo-finance/securo) com treze aparências conhecidas de editores de código, cada uma com o par claro e escuro: GitHub, VS Code, One, Nord, Solarized, Rosé Pine, Everforest, Catppuccin, Gruvbox, Night Owl, Tokyo Night, Dracula e Monokai.

É um plugin só de temas. Não tem código, não acessa a rede e não lê nenhum dado do workspace.

Este projeto não é afiliado a nenhum dos temas originais nem endossado por seus autores. Os nomes identificam de onde cada paleta vem; os créditos estão [no fim](#créditos).

## Os temas

| Tema | Claro | Escuro | Acento | Caráter |
|---|---|---|---|---|
| GitHub | Light | Dark | Azul | Neutros frios; a cor fica nos gráficos |
| VS Code | Light+ | Dark+ | Azul | O padrão do Visual Studio Code; o mais familiar para quem programa |
| One | One Light | One Dark | Azul | Cores de sintaxe já dessaturadas |
| Nord | Snow Storm | Polar Night | Azul-gelo | Frio e contido |
| Solarized | Light | Dark | Azul | Fundo com cor própria: creme ou azul-petróleo |
| Rosé Pine | Dawn | Moon | Lilás | Rosado e suave, de baixo contraste |
| Everforest | Light | Dark | Verde-água | Verde-musgo sobre creme ou cinza-esverdeado |
| Catppuccin | Latte | Mocha | Lilás | Tons pastel, muitos matizes |
| Gruvbox | Light | Dark | Laranja | Quente e terroso |
| Night Owl | Light Owl | Night Owl | Verde-água no claro, azul no escuro | Azul-marinho profundo; feito pensando em pouca luz e daltonismo |
| Tokyo Night | Day | Night | Azul | Escuro profundo com cores acesas; no Day, o texto é azul |
| Dracula | Alucard | Dracula | Roxo | Verde, rosa e amarelo saturados no escuro |
| Monokai | Monokai claro | Monokai | Ciano | O mais vivo |

O claro, escuro ou "seguir o sistema" continua sendo escolhido à parte, nas preferências do Securo: cada tema traz as duas variantes, e o Securo usa a que corresponde ao modo.

A fonte não muda. Os temas não definem `font`, então o texto segue na fonte do próprio Securo, e não na fonte monoespaçada de um editor.

## Como uma paleta de editor vira um tema do Securo

Um tema do Securo tem 23 cores. Cada uma recebe um papel da paleta original:

| No Securo | Na paleta do editor |
|---|---|
| Fundo da página | A superfície mais recuada (barra lateral, no escuro) |
| Cartão | O fundo do editor |
| Texto | O texto padrão |
| Texto secundário | A cor de comentário |
| Neutro e borda | Linha atual, seleção ou divisória |
| Acento | A cor de função ou de palavra-chave mais associada ao tema |
| Entradas e saídas | O verde e o vermelho do tema |
| Séries de gráfico | As cores de sintaxe, numa ordem que afasta matizes vizinhos |

No Monokai o acento é o ciano e no Everforest é o verde-água, porque o verde fica reservado para entradas (e o rosa do Monokai, para saídas). O Rosé Pine não tem verde: entradas usam o "foam" e saídas, o "love".

Onde a paleta tem menos de 12 cores de sintaxe, uma segunda volta repete os mesmos matizes um passo mais claros (mais escuros, nos temas escuros).

## O que difere dos originais

O Securo exige de um tema mais do que um editor exige: texto a 4,5:1 sobre o fundo e sobre o cartão (WCAG 1.4.3). Este plugin também leva as marcas de gráfico a 3:1 sobre o cartão (WCAG 1.4.11). Onde a cor original não chega lá, o `build.py` muda só a luminosidade dela, mantendo matiz e saturação.

As mudanças que mais aparecem:

- **Texto secundário.** A cor de comentário dos editores é fraca de propósito. Aqui ela rotula valores e datas, então foi ajustada em 20 das 26 variantes.
- **Acento.** Ajustado em 11 variantes, quase todas claras, para o texto do botão principal ficar legível.
- **Amarelos e verdes claros** de gráfico, escurecidos nos temas claros.
- **Texto do Tokyo Night Day e do Everforest Light**, um pouco mais escuro para ser legível também sobre o preenchimento neutro.

Todas as cores que diferem do original, geradas por `build.py`:

<!-- ajustes:início -->
| Tema | Variante | Papel | Original | Usada |
|---|---|---|---|---|
| GitHub | Light | texto secundário | `#656D76` | `#626A73` |
| GitHub | Light | série 9 | `#54AEFF` | `#3C98E7` |
| GitHub | Light | série 10 | `#4AC26B` | `#29A853` |
| GitHub | Light | série 11 | `#C297FF` | `#A97EE4` |
| One | One Light | texto secundário | `#A0A1A7` | `#626368` |
| One | One Light | acento | `#4078F2` | `#376EE8` |
| One | One Dark | texto secundário | `#5C6370` | `#979EAC` |
| One | One Dark | série 8 | `#BE5046` | `#C15349` |
| Monokai | Monokai claro | texto secundário | `#75715E` | `#696653` |
| Monokai | Monokai claro | acento | `#66D9EF` | `#008095` |
| Monokai | Monokai claro | entradas | `#A6E22E` | `#679D00` |
| Monokai | Monokai claro | série 2 | `#FD971F` | `#DA7700` |
| Monokai | Monokai claro | série 3 | `#AE81FF` | `#A578F5` |
| Monokai | Monokai claro | série 4 | `#E6DB74` | `#9D9222` |
| Monokai | Monokai claro | série 5 | `#A6E22E` | `#679D00` |
| Monokai | Monokai | texto secundário | `#75715E` | `#AEAA96` |
| Solarized | Light | texto secundário | `#586E75` | `#4D6369` |
| Solarized | Light | acento | `#268BD2` | `#0078BE` |
| Solarized | Light | entradas | `#859900` | `#829600` |
| Solarized | Light | série 4 | `#2AA198` | `#209B92` |
| Solarized | Light | série 6 | `#B58900` | `#B28600` |
| Solarized | Light | série 7 | `#859900` | `#829600` |
| Solarized | Dark | texto secundário | `#93A1A1` | `#9FADAD` |
| Solarized | Dark | acento | `#268BD2` | `#3698DF` |
| Solarized | Dark | saídas | `#DC322F` | `#E73E39` |
| Solarized | Dark | série 2 | `#CB4B16` | `#D2521F` |
| Solarized | Dark | série 3 | `#6C71C4` | `#6F74C7` |
| Solarized | Dark | série 5 | `#D33682` | `#DA3D88` |
| Solarized | Dark | série 8 | `#DC322F` | `#E73E39` |
| Dracula | Dracula | texto secundário | `#6272A4` | `#91A3D8` |
| Nord | Snow Storm | acento | `#5E81AC` | `#53759F` |
| Nord | Snow Storm | entradas | `#A3BE8C` | `#7C9565` |
| Nord | Snow Storm | série 2 | `#D08770` | `#C37B64` |
| Nord | Snow Storm | série 3 | `#B48EAD` | `#A782A1` |
| Nord | Snow Storm | série 4 | `#8FBCBB` | `#6B9796` |
| Nord | Snow Storm | série 6 | `#EBCB8B` | `#A7894A` |
| Nord | Snow Storm | série 7 | `#A3BE8C` | `#7C9565` |
| Nord | Snow Storm | série 8 | `#81A1C1` | `#7292B1` |
| Nord | Snow Storm | série 9 | `#88C0D0` | `#6097A7` |
| Nord | Polar Night | saídas | `#BF616A` | `#D3737C` |
| Nord | Polar Night | série 5 | `#BF616A` | `#D3737C` |
| Nord | Polar Night | série 9 | `#5E81AC` | `#6D90BC` |
| Gruvbox | Light | série 11 | `#689D6A` | `#5F9461` |
| Gruvbox | Light | série 12 | `#D79921` | `#BA7D00` |
| Gruvbox | Dark | texto secundário | `#A89984` | `#B1A28D` |
| Tokyo Night | Day | texto | `#3760BF` | `#2C54B2` |
| Tokyo Night | Day | texto secundário | `#6172B0` | `#485893` |
| Tokyo Night | Day | acento | `#2E7DE9` | `#2070DB` |
| Tokyo Night | Night | texto secundário | `#565F89` | `#8D97C5` |
| Catppuccin | Latte | texto secundário | `#6C6F85` | `#5E6176` |
| Catppuccin | Latte | entradas | `#40A02B` | `#3D9D27` |
| Catppuccin | Latte | série 2 | `#FE640B` | `#F05600` |
| Catppuccin | Latte | série 4 | `#EA76CB` | `#D260B4` |
| Catppuccin | Latte | série 6 | `#DF8E1D` | `#C47500` |
| Catppuccin | Latte | série 7 | `#40A02B` | `#3D9D27` |
| Catppuccin | Latte | série 9 | `#209FB5` | `#0896AC` |
| Catppuccin | Latte | série 10 | `#7287FD` | `#6A7EF3` |
| Catppuccin | Latte | série 12 | `#DD7878` | `#CF6C6C` |
| Rosé Pine | Dawn | texto secundário | `#797593` | `#686481` |
| Rosé Pine | Dawn | acento | `#907AA9` | `#816B99` |
| Rosé Pine | Dawn | série 2 | `#EA9D34` | `#C87E00` |
| Rosé Pine | Dawn | série 6 | `#D7827E` | `#CD7975` |
| Rosé Pine | Moon | texto secundário | `#908CAA` | `#A5A1C0` |
| Everforest | Light | texto | `#5C6A72` | `#56646C` |
| Everforest | Light | texto secundário | `#829181` | `#576556` |
| Everforest | Light | acento | `#35A77C` | `#00855C` |
| Everforest | Light | entradas | `#8DA101` | `#819400` |
| Everforest | Light | saídas | `#F85552` | `#F4524F` |
| Everforest | Light | série 2 | `#F57D26` | `#E06A00` |
| Everforest | Light | série 3 | `#DF69BA` | `#D863B4` |
| Everforest | Light | série 5 | `#DFA000` | `#BE8100` |
| Everforest | Light | série 6 | `#F85552` | `#F4524F` |
| Everforest | Light | série 7 | `#8DA101` | `#819400` |
| Everforest | Dark | texto secundário | `#859289` | `#A0AEA4` |
| VS Code | Light+ | texto secundário | `#717171` | `#686868` |
| VS Code | Light+ | acento | `#007ACC` | `#0077C9` |
| VS Code | Dark+ | texto secundário | `#9A9A9A` | `#9D9D9D` |
| VS Code | Dark+ | acento | `#007ACC` | `#0077C9` |
| Night Owl | Light Owl | texto secundário | `#989FB1` | `#5B6171` |
| Night Owl | Light Owl | acento | `#2AA298` | `#00837A` |
| Night Owl | Light Owl | série 8 | `#E0AF02` | `#B98900` |
| Night Owl | Night Owl | texto secundário | `#637777` | `#92A7A7` |
<!-- ajustes:fim -->

Algumas superfícies não vêm da paleta original, porque ela não tem cor para o papel:

- **Monokai claro** não é um tema oficial. O único Monokai claro do autor faz parte do Monokai Pro, que é comercial e não foi usado. Aqui os seis matizes do Monokai clássico ficam sobre um fundo de papel escolhido para este plugin.
- **Solarized:** o neutro e a borda são passos intermediários entre os tons de base.
- **Alucard:** o fundo da página, o neutro e a borda são tons do fundo oficial (`#FFFBEB`).
- **Nord Snow Storm:** o cartão (`#F8F9FB`) é um passo acima do `nord6`.
- **VS Code:** o texto secundário vem da cor de descrição da interface, não do verde de comentário, que entra como série de gráfico. No Dark+ essa cor é o texto a 70% de opacidade; aqui está misturada ao fundo (`#9A9A9A`). O cartão é o fundo do editor e a página, o da barra lateral, então no Dark+ o cartão é mais escuro que a página.
- **Rosé Pine Dawn** usa o texto da paleta atual (`#464261`); a extensão oficial para VS Code ainda traz o valor antigo.
- **Night Owl:** a página usa o `#010E1A`, que no original é só a barra de título inativa.
- **GitHub** usa os valores do Primer Primitives 7.15.0; versões mais novas mudaram alguns cinzas.
- **Gruvbox** usa o fundo claro "soft" e o escuro "hard".
- **Tokyo Night Night** usa as superfícies do tema para VS Code, mais o `#292E42` e o `#414868` da mesma família.

## Limites conhecidos

- A borda dos campos de formulário fica entre 1,3:1 e 1,9:1 sobre o cartão, abaixo dos 3:1 do WCAG 1.4.11. O Securo usa o mesmo token para a borda dos campos e para todas as divisórias; o tema padrão do Securo tem a mesma limitação.
- Entradas e saídas usam o verde e o vermelho de cada tema, que em alguns têm luminosidade parecida. Quem confunde as duas cores depende do sinal e do rótulo.
- A cor de erro e o movimento da interface são do Securo e não mudam com o tema.

Para um conjunto desenhado para distrair menos, veja o plugin [Foco](https://github.com/augustaklug/securo-foco).

## Instalar

Requer Securo 0.24.0 ou mais novo, com `PLUGINS_ENABLED`.

1. Abra o catálogo de plugins do Securo e instale **Temas de editor**.
2. Na biblioteca, aba **Temas**, escolha um dos treze.

Para um catálogo próprio, inclua esta pasta ao montar o índice (no deploy privado: `python deploy/build_index.py deploy/plugin-index/site ../securo-editor-themes …`).

## Mudar ou acrescentar um tema

As paletas originais ficam em `PALETTES`, no `build.py`. O manifesto e a tabela de ajustes deste README são escritos a partir delas.

```sh
python build.py           # reescreve securo-plugin.json e a tabela de ajustes
python -m pytest          # confere os contrastes e se o README lista todos os ajustes
SECURO_BACKEND=/caminho/securo/backend python -m pytest   # roda também o validador do Securo
```

Mude sempre o `build.py`, nunca o JSON: o primeiro teste falha se os dois divergirem.

O ícone (`icon.png`, 256 px) são linhas de código desenhadas como barras, nas cores do One Dark.

## Créditos

As paletas pertencem a seus autores. Este plugin usa os valores de cor publicados por eles e os adapta como descrito acima.

| Tema | Autor | Fonte | Licença |
|---|---|---|---|
| GitHub | GitHub, Inc. | [primer/primitives](https://github.com/primer/primitives) | MIT |
| One Light e One Dark | GitHub, Inc. (Atom) | [atom/atom](https://github.com/atom/atom), [atom/one-light-syntax](https://github.com/atom/one-light-syntax) | MIT |
| Monokai | Wimer Hazenberg | [monokai.nl](https://monokai.nl), [textmate/monokai.tmbundle](https://github.com/textmate/monokai.tmbundle); superfícies como na versão do [VS Code](https://github.com/microsoft/vscode) (MIT) | Sem licença publicada para o original |
| Solarized | Ethan Schoonover | [altercation/solarized](https://github.com/altercation/solarized) | MIT |
| Dracula e Alucard | Zeno Rocha e contribuidores | [dracula/dracula-theme](https://github.com/dracula/dracula-theme), [draculatheme.com/spec](https://draculatheme.com/spec) | MIT |
| Nord | Sven Greb | [nordtheme/nord](https://github.com/nordtheme/nord) | MIT |
| Gruvbox | Pavel Pertsev | [morhetz/gruvbox](https://github.com/morhetz/gruvbox) | MIT |
| Tokyo Night (Night) | Enkia | [tokyo-night/tokyo-night-vscode-theme](https://github.com/tokyo-night/tokyo-night-vscode-theme) | MIT |
| Tokyo Night (Day) | Folke Lemaitre | [folke/tokyonight.nvim](https://github.com/folke/tokyonight.nvim) | Apache-2.0 |
| Rosé Pine Dawn e Moon | Rosé Pine | [rose-pine/palette](https://github.com/rose-pine/palette), [rosepinetheme.com](https://rosepinetheme.com) | MIT |
| Everforest | sainnhe | [sainnhe/everforest](https://github.com/sainnhe/everforest) | MIT |
| VS Code Light+ e Dark+ | Microsoft | [microsoft/vscode](https://github.com/microsoft/vscode) (`extensions/theme-defaults`) | MIT |
| Night Owl e Light Owl | Sarah Drasner | [sdras/night-owl-vscode-theme](https://github.com/sdras/night-owl-vscode-theme) | MIT |
| Catppuccin Latte e Mocha | Catppuccin | [catppuccin/palette](https://github.com/catppuccin/palette) | MIT |

O espaço de cor usado nos ajustes é o [OKLab/OKLCH](https://bottosson.github.io/posts/oklab/), de Björn Ottosson; as matrizes de conversão em `build.py` são as publicadas por ele. O contrato de temas e a fórmula de contraste são do [Securo](https://github.com/securo-finance/securo).

## Licença

O código e o manifesto deste plugin: [AGPL-3.0-only](LICENSE), a mesma do Securo. As paletas originais seguem as licenças da tabela acima.
