# Folhas de estilo de vídeo: Usina Vídeos (dez. 2026)

Usar estas regras em todos os Reels, Shorts e cortes. A ferramenta `_tools/editor_ia.py` já as aplica com `--marca`.

## Regras comuns
- **Formato:** 1080×1920, 30 fps, áudio normalizado a −14 LUFS.
- **Gancho nos primeiros 3–4 s:** uma pergunta ou um facto forte, numa caixa de cor da marca, no topo.
- **Corte:** tirar as pausas acima de ~0,45 s, as repetições e os «ãh». O ritmo fica mais rápido sem soar cortado.
- **Legendas palavra a palavra:**
  - blocos de até 3 palavras, com quebra na pontuação;
  - a palavra falada fica na cor de destaque;
  - posição acima da zona da interface do Instagram (os 300 px de baixo ficam livres).
- **Rever antes de exportar:** storyboard com 12 imagens e transcrição para corrigir nomes próprios.
- **Fecho:**
  - cartão final com o site da marca, nos últimos 3 s;
  - quando fizer sentido, um pedido de comentário com palavra-chave (ex.: «Comente VÍDEO»).
- **Proibido:**
  - promessas de resultados;
  - imagens de IA sem a etiqueta «Simulação» ou «Editada com IA»;
  - imagens de TV;
  - música sem licença.
- **Voz:** a do Freire ou a do cliente, nunca locução sintética.

## Motores e Ação (`--marca mea`)
- **Fonte:** Barlow Condensed ExtraBold, em maiúsculas.
- **Cores:** legenda branca com contorno preto, destaque amarelo #FFD400, caixa do gancho azul #1E6FE0 (ou «URGENTE» em vermelho).
- **Elementos:**
  - escudo MA de 150 px no canto superior direito;
  - crédito pequeno da origem das imagens.
- **Fim:** «Matéria completa · motoreseacao.com».
- **Lives SEXTOU:** de cada live saem 3 a 5 cortes verticais com legenda e gancho.

## Usina Vídeos (`--marca usina`)
- **Fonte:** Anton, em maiúsculas.
- **Cores:** legenda creme #F4F4F1, destaque amarelo #E5AE29, caixa do gancho verde #3EB15C, fundo carvão #211E1F.
- **Formatos que vendem:**
  - «antes/depois»: o vídeo bruto lado a lado com o editado;
  - bastidores das reportagens;
  - imóvel em cima e pessoa a falar em baixo.
- **Fim:** «usinavideos.pt · @usina.videos».

## Cordial Level (`--marca cordial`)
- **Fontes:** Mulish nas legendas, sem maiúsculas; Cormorant Garamond nos títulos.
- **Cores:** navy #1B3A6B, dourado #B8962E, creme #F7F5F0.
- **Imagem:** sem imagens de IA. A capa é sempre fachada, sala ou quarto, nunca o teto.
- **Contactos:**
  - Casemiro (WhatsApp) e Francisco, com «chamada para a rede móvel nacional»;
  - sem preços nem rentabilidades nos ganchos.
- **Fim:** «Cordial Level | CENTURY 21 Arquitectos · AMI 11414».

## Norte Basket (`--marca nortebasket`)
- **Fonte:** Barlow Condensed ExtraBold, em maiúsculas.
- **Cores:** azul-noite #081629 e #16325A, destaque laranja-bola #E8772E.
- **Elementos:**
  - logo NB no canto superior direito;
  - nome e número do atleta no gancho;
  - resultado no fecho.
- **Fim:** «usinavideos.pt/nortebasket».
- **Menores:** só com autorização dos pais.

## Fluxo de trabalho (pasta «Editor de vídeo com IA» na Secretária)
1. **`1-Video bruto`:** o Freire grava como sempre e deixa aqui o ficheiro.
2. **`2-Referencias`:** vídeos de que gosta (3 a 5), para afinar o estilo.
3. **Pedido ao Claude:** «Edita o vídeo X para a marca Y, gancho: …».
4. **Primeira edição:** o Claude transcreve, corta, legenda e devolve o storyboard e a transcrição para aprovar.
5. **Ajustes:** correções de nomes, outro gancho, legenda mais acima, etc.
6. **`3-Videos prontos`:** depois do «sim», o vídeo final fica aqui e pode ser agendado no Metricool.
