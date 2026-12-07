# Rotina de produção — Doido, Mas Real (@doido.masreal)

Canal dark de curiosidades em português. Shorts verticais, 60 a 80 segundos, com voz do ElevenLabs. Tudo o mais — ilustrações, animação, legendas, trilha e capa — é feito por código neste repositório. **Não usar geração de imagem ou vídeo por IA.**

Postagens: **12:00 e 18:00 (America/Sao_Paulo), todos os dias, públicas.** As tarefas rodam às 10:41 e às 16:41 e agendam o post no vidIQ para o horário certo.

## 1. Preparar
- Clone este repositório (com permissão de escrita). Leia `historico.md` para não repetir temas nem fatos.
- Pasta do vídeo: `videos/AAAA-MM-DD-HHMM-<tema>/` (HHMM = 1200 ou 1800).

## 2. Ideia baseada no que viralizou lá fora
- Pesquise Shorts em inglês que viralizaram com `youtube_make_api_get_request` do Zapier (só leitura):
  - `GET https://www.googleapis.com/youtube/v3/search` com `part=snippet`, `type=video`, `videoDuration=short`, `order=viewCount`, `relevanceLanguage=en`, `publishedAfter=<90 dias atrás>`, `maxResults=25` e um `q` do tema do dia.
  - Depois `GET https://www.googleapis.com/youtube/v3/videos` com `part=statistics,snippet` e os ids para ver views e likes.
- Alterne o tema a cada vídeo:
  corpo humano · animais · espaço · oceano · história · comida · psicologia · lugares do mundo · objetos do dia a dia · tecnologia · natureza · insetos.
  Exemplos de `q`: "weird facts that sound fake", "animal facts you didn't know", "space facts #shorts".
- Escolha o ângulo que mais viralizou (formato lista de curiosidades). **Não copie.** Escreva um roteiro próprio em português.
- **Só fatos bem estabelecidos.** Confira cada fato com uma busca na web. Na dúvida, troque o fato.

## 3. Roteiro (narração)
- 8 fatos, cerca de 170 a 200 palavras, para dar 60 a 80 s.
- **1ª frase:** gancho forte em menos de 2 s, como "Seu estômago tenta se digerir todo dia."
- **2ª frase:** "E essa nem é a coisa mais doida…", ou uma variação.
- **Cada fato:** 1 ou 2 frases curtas. Escreva números com algarismos ("206 ossos", "20%").
- **Fechamento fixo:** "Doido, mas real. Comenta qual te pegou e segue pra parte dois."
- Frases terminam com `.`, `!` ou `?`. O alinhamento das legendas conta as frases por essa pontuação.

## 4. Voz (único uso do ElevenLabs)
- `creative_generate_speech` com `voice_id: 8lHuEkQGoGlksWKGxlja` (Carlitos), `model_id: eleven_v4` e `generations_count: 1`. Comece o prompt com `[animado, ritmo rápido]`.
- Espere cerca de 40 s. Depois chame `creative_get_generations` e baixe o `full_res_url` com `curl` para `voz.mp3` na pasta do vídeo.

## 5. Arte (desenhada por você, em SVG)
- Estilo fixo: cartoon plano, contorno escuro `#2a1630` com 10 px, gradientes suaves e personagens com carinha.
- Use os helpers de `art_lib/biblioteca.py` (`DEFS`, `STROKE`, `face()`, `svg()`). Também dá para reaproveitar as artes prontas em `art_lib/*.svg`: stomach, stomach_shield, spine, brain_battery, brain_block, bone_big, bone_small, tickle, eye, o2, logo.
- Salve as artes novas em `videos/<pasta>/art/<nome>.svg`, com uma por fato e algumas sprites pequenas.
- Se uma arte nova ficar boa e genérica, copie também para `art_lib/`.

## 6. spec.json
Use `videos/000-corpo-humano/spec.json` como modelo. Campos:
- `slug`, `titulo_youtube`, `descricao`, `tags`, `narration` (texto exato enviado ao ElevenLabs, sem a tag de emoção).
- `scenes`: a primeira é `{"type":"hook", "hook_title":[3 linhas], "art":..., "anim":"shake"}`. Depois vem uma por fato, com `{"from_sentence": i, "num":"#1", "title":"TÍTULO CURTO", "art":...}`. A última é `{"type":"outro","from_sentence": i,"art":"logo"}`.
  - `from_sentence` é o índice (base 0) da frase em que a cena começa.
  - Opcionais:
    - `anim`: float, shake, wiggle, pulse ou spin
    - `art_size`, `art_y`
    - `art2: {name, at_sentence, delay}`
    - `pills: [{text, at_sentence, delay, y, color: yellow|white|red|green|blue, size}]`
    - `sprites: [{name, mode: orbit|rise, count, size, at_sentence}]`
    - `counter: {from, to, at_sentence, to_sentence, fmt}`
- `thumb`: `{line1, line2, pill, arts:[2 nomes]}`. A capa tem 1280x720.

## 7. Render
```
python3 engine/render.py videos/<pasta> --preview   # gera preview.png + capa.jpg — OLHE os dois e corrija sobreposições
python3 engine/render.py videos/<pasta>             # vídeo final <slug>.mp4 (~3 min)
```
Confira a duração (60 a 80 s) e veja alguns quadros do mp4 com `ffmpeg -ss`.

## 8. Publicar (vidIQ só para postar)
1. Commit da pasta do vídeo (spec, art, voz.mp3, capa.jpg) em `main` e push. O mp4 não vai para `main`.
2. Hospedagem do arquivo: em uma pasta temporária, crie um repositório git com a branch órfã `saida` contendo só `<slug>.mp4` e `capa.jpg`. Depois faça `git push -f origin saida`. Links públicos:
   - `https://raw.githubusercontent.com/italobragioni/doido-mas-real/saida/<slug>.mp4`
   - `https://raw.githubusercontent.com/italobragioni/doido-mas-real/saida/capa.jpg`
3. `vidiq_video_upload` com `url` = link do mp4. Ele devolve o `uploadId`.
4. `vidiq_upload_image` com `image` = link da capa. Ele devolve o `imageId`.
5. `vidiq_social_post_draft_create` com:
   - `platform: YOUTUBE`
   - `platformAccountId: UCXF_LXssYQfK9Ikr3_77MFQ`
   - `privacyStatus: public`
   - `publishAt`: hoje às `12:00:00-03:00` ou `18:00:00-03:00`. Se o horário já passou, omita e publique na hora.
   - `title`: até 100 caracteres, terminando com `#shorts`
   - `text`: descrição com 2 linhas sobre os fatos, "Segue o @doido.masreal pra mais coisas doidas, mas reais." e hashtags
   - `tags`
   - `thumbnailImageId`
   - `categoryId: 27`
   Não aceite as ofertas de legenda ou corte de pausas: o vídeo já tem legenda.
6. `vidiq_social_post_publish` com o `postId` e a `revision`. **O Italo já aprovou em 07/12/2026 a publicação automática diária às 12:00 e às 18:00, sem confirmação a cada vídeo.**
7. Confira com `vidiq_social_post_status` que ficou `scheduled` ou `completed`.
8. Acrescente uma linha em `historico.md`, faça commit e push.
- O plano grátis do vidIQ permite 3 uploads no YouTube por dia (zera à meia-noite do Pacífico). 2 por dia cabem.
- **Não use outras ferramentas pagas do vidIQ** (gerar vídeo, imagem, outliers etc.). Pesquisa só pelo Zapier e pela web.

## CONFIG
- Canal: Doido, Mas Real — `UCXF_LXssYQfK9Ikr3_77MFQ`
- Zapier: use só `youtube_make_api_get_request` para pesquisar virais (leitura). Nunca poste pelo Zapier: a conexão dele é do canal Cidade Blocolândia.
- Voz ElevenLabs: `8lHuEkQGoGlksWKGxlja` (Carlitos), modelo `eleven_v4`

## 9. Avisar
Mande ao Italo uma mensagem curta (`SendUserMessage`) com o título, o horário agendado e os 8 fatos. Se algo falhar (voz, render, upload), diga exatamente onde parou.
