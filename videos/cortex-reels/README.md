# CORTEX — Reels (9:16, 38 s)

Vídeo promocional vertical para Reels/Stories: a construção da marca na
grade, a grade do sistema e o sistema funcionando em 4 passos, com trilha
própria. Não fala de planos.

## Estrutura (120 BPM: 1 tempo = 0,5 s)

| Tempo | Cena |
|---|---|
| 0–2 s | O quadrado azul cai com o impacto |
| 2–8 s | O símbolo construído sozinho; depois ele entra na marca, com as guias medidas |
| 8–10 s | Drop: "Sistema operacional da barbearia" |
| 10–12 s | A grade do sistema vira a Agenda real |
| 12–16 s | Passo 1 · Agenda: confirma, cliente chegou, o dia se conta |
| 16–20 s | Passo 2 · Atendimento: serviço + produto, fecha em dinheiro |
| 20–24 s | Passo 3 · Caixa: saldo, venda e comissão aparecem sozinhos |
| 24–28 s | Passo 4 · Gestão: Início e Clientes |
| 28–30 s | O barbeiro no celular |
| 30–34 s | "Um corte. Tudo resolvido." |
| 34–38 s | A marca |

## Medidas da marca

As guias da cena 2 vêm da Panchang 700 a 96 px medida no navegador (não
estimadas): topo da linha em 880, altura das maiúsculas em 895, linha de
base em 962 e o símbolo de 19,2 px com o canto em (734, 943). Mudou o
tamanho ou a fonte? Meça de novo antes de mexer nas guias.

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
