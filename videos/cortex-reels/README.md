# CORTEX — Reels (9:16, 30 s)

Vídeo promocional vertical para Reels/Stories: a construção da marca na
grade, a grade do sistema e o sistema funcionando, com trilha própria.
Não fala de planos.

## Estrutura (120 BPM: 1 tempo = 0,5 s)

| Tempo | Cena |
|---|---|
| 0–2 s | O quadrado azul cai com o impacto |
| 2–8 s | Construção da marca na grade: guias, caixas das letras, o símbolo de 0,20 em |
| 8–10 s | Drop: "Sistema operacional da barbearia" |
| 10–13 s | A grade do sistema: colunas e wireframe que vira a Agenda real |
| 13–19 s | Um corte por segundo: Agenda, Atendimento, Caixa, Números, Clientes, celular |
| 19–21 s | Montagem rápida |
| 21–25 s | "Um corte. Tudo resolvido." |
| 25–30 s | A marca |

## Regras

- Telas: capturas dos componentes da landing (`app/_landing/screens.tsx`),
  com dados de exemplo. O vídeo termina dizendo isso.
- Sem texto vazado com contorno: a Panchang é variável e o traço mostra as
  sobreposições internas da fonte. Use letra cheia em tom apagado.
- Trilha original, sintetizada em `scripts/trilha.py` (sem samples nem
  música de terceiros).

## Gerar

```bash
# telas atualizadas: rode a captura do projeto cortex-em-acao e copie
# agenda-s3, atendimento, modal, caixa-depois, inicio, clientes e
# phone-profissional para assets/telas/
pip install numpy && python3 scripts/trilha.py          # assets/trilha.wav
npx hyperframes@0.8.78 lint
npx hyperframes@0.8.78 render --quality high --output renders/reels-mudo.mp4
ffmpeg -y -i renders/reels-mudo.mp4 -i assets/trilha.wav -c:v libx264 -crf 23 \
  -maxrate 10M -bufsize 20M -pix_fmt yuv420p -c:a aac -b:a 256k -shortest \
  -movflags +faststart renders/cortex-reels.mp4
```
