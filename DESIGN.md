---
version: "1.0"
name: CFM Palermo — Sala prove & carta calda
description: "Sistema visivo della landing CFM Centro di Formazione Musicale (Palermo). Formato DESIGN.md di VoltAgent/awesome-design-md. Direzione ricavata dagli spazi reali del centro (sala prove in gommapiuma nera con pannelli in legno e LED bianchi, reception rossa con logo-chitarra) e adattata da due analisi della raccolta: Suno (stanza d'ascolto scura, pill avorio, serif editoriale) e Oura (carta crema, serif per le emozioni, sans per i fatti)."
references:
  - https://github.com/VoltAgent/awesome-design-md
  - https://getdesign.md/suno/design-md
  - https://getdesign.md/oura/design-md

colors:
  night: "#0f0e0d"        # gommapiuma della sala prove: fondo delle bande scure
  night-raised: "#1b1917" # superfici sopra night
  ivory: "#f6f1ea"        # carta calda: fondo principale
  surface: "#ffffff"
  ink: "#16130f"          # testo su carta
  ink-soft: "#57524b"     # testo secondario su carta (7:1 su ivory)
  on-night: "#f6f1ea"     # testo su night
  on-night-soft: "#bdb5aa"
  red: "#c8102e"          # rosso CFM (parete reception, logo): unico colore d'azione
  red-deep: "#a00d25"     # hover
  oak: "#dcb784"          # pannelli in legno della sala prove: eyebrow su night
  hairline: "#e2d8ca"
  hairline-night: "#2c2926"

typography:
  display:   { fontFamily: serif-stack, fontSize: "clamp(2.6rem, 1.5rem + 4.2vw, 4.75rem)", fontWeight: 400, lineHeight: 1.04, letterSpacing: "-0.02em" }
  heading:   { fontFamily: serif-stack, fontSize: "clamp(2rem, 1.4rem + 2.4vw, 3.25rem)", fontWeight: 400, lineHeight: 1.08, letterSpacing: "-0.015em" }
  title:     { fontFamily: sans-stack, fontSize: 1.375rem, fontWeight: 600, lineHeight: 1.25 }
  lead:      { fontFamily: sans-stack, fontSize: 1.25rem, fontWeight: 400, lineHeight: 1.5 }
  body:      { fontFamily: sans-stack, fontSize: 1.0625rem, fontWeight: 400, lineHeight: 1.6 }
  small:     { fontFamily: sans-stack, fontSize: 0.875rem, fontWeight: 500, lineHeight: 1.45 }
  eyebrow:   { fontFamily: sans-stack, fontSize: 0.75rem, fontWeight: 700, lineHeight: 1.2, letterSpacing: "0.14em", transform: uppercase }

rounded: { sm: 8px, md: 16px, lg: 28px, full: 9999px }
spacing: { xs: 8px, sm: 12px, md: 16px, lg: 24px, xl: 40px, section: "clamp(4rem, 9vw, 8rem)" }
---

## 1. Tema visivo e atmosfera

La pagina alterna due "mondi" presi dagli spazi del centro:

- **Mondo notte** (`night`): è la sala prove con le luci spente. Hero, banda RSL e footer stanno qui. La foto reale della sala, con i pannelli in legno e le strisce LED, porta il colore. L'interfaccia resta in secondo piano.
- **Mondo carta** (`ivory`): è dove si legge, cioè corsi, spazi, recensioni e contatti. Ha molta aria e separatori sottili.

Il tono è serio e caldo insieme, come dice la recensione usata come gancio. Niente gradienti decorativi, glassmorphism o griglie di icone.

## 2. Colori e ruoli

- **Rosso CFM** (`red`) è l'**unico** colore d'azione: pulsante primario, link di chiamata, stelle. Viene dalla parete rossa della reception e dal logo. Non va usato come testo sul nero (contrasto 3,3:1).
- **Rovere** (`oak`) serve solo per gli eyebrow e i dettagli nel mondo notte (9,9:1 su `night`).
- I testi su carta usano `ink` e `ink-soft`, quelli sul nero `on-night` e `on-night-soft`.
- Le foto reali sono molto colorate (pareti arancio, verde e rosse). L'interfaccia quindi resta neutra, per non entrare in competizione con le immagini.

## 3. Tipografia

- **Serif per l'emozione, sans per i fatti** (regola presa da Oura e Suno). Il serif si usa solo per display e titoli di sezione; corpo, pulsanti ed etichette usano la sans.
- Nessun font web: per vincolo di progetto non ci sono dipendenze esterne. I font di sistema sono:
  - serif: `"Iowan Old Style", "Palatino Linotype", "Book Antiqua", Palatino, Georgia, serif`;
  - sans: `system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`.
- Scala chiusa di 7 dimensioni (vedi front-matter). Non aggiungerne altre.
- I titoli display usano peso 400 e tracking negativo: la gerarchia nasce dalla dimensione, non dal grassetto.

## 4. Componenti

| Componente | Stile |
|---|---|
| Pulsante primario | pill `red`, testo bianco, altezza minima 48px, peso 600 |
| Pulsante secondario su notte | pill trasparente, bordo `on-night` al 40%, testo `on-night` |
| Pulsante secondario su carta | pill trasparente, bordo `ink`, testo `ink` |
| Eyebrow | maiuscolo, 0.75rem, tracking 0.14em; `red` su carta, `oak` su notte |
| Riga elenco (corsi/servizi) | separatore sottile superiore, numero tabellare in `ink-soft`, titolo in `title` |
| Foto | `rounded.lg`, `object-fit: cover`, didascalia `small` sotto l'immagine, mai sopra |
| Citazione | serif `heading` o `lead`, virgolette tipografiche, attribuzione `small` |

Stati: hover con il colore più profondo; focus visibile con un contorno da 3px `oak` sul nero e `red` sulla carta, offset 3px.

## 5. Layout

- Contenitore massimo di 1200px con margini fluidi `min(100% - 2.5rem, 1200px)`.
- Ritmo verticale ampio (`spacing.section`). Le sezioni si separano con il cambio di mondo o con molto spazio, non con le card.
- Galleria a "bento" su 12 colonne da desktop (7/5 e 5/7), una colonna su mobile.
- Corsi e servizi sono elenchi tipografici con separatori, non card con icone.

## 6. Profondità

Superfici piatte. L'unica profondità è quella delle foto. Non si usano ombre, tranne un'ombra quasi impercettibile sulla foto dell'hero per staccarla dal nero.

## 7. Da fare / Da non fare

**Da fare**
- Usare solo foto reali del centro (vedi §10).
- Tenere il rosso solo per le azioni.
- Mantenere i dati verificati: indirizzo, telefono, 4,9 su 16 recensioni, orari "da confermare".

**Da non fare**
- Inventare docenti, prezzi, recensioni o certificazioni.
- Usare foto stock di altre scuole. Attenzione all'omonima "CFM" di Brescia (`scuolacfm.it`) e alla "Centro Formazione Musicale" di Noto/Pachino: non sono questo centro.
- Usare gradienti decorativi, effetti vetro o metriche "hero" generiche.

## 8. Comportamento responsive

- Breakpoint: 640px (2 colonne per elenchi), 960px (hero a 2 colonne, bento attivo).
- Target touch di almeno 48px. Su mobile i pulsanti dell'hero vanno a tutta larghezza.
- Le immagini hanno `width` e `height` espliciti; l'hero è `eager`/`fetchpriority=high`, le altre sono `lazy`.
- Con `prefers-reduced-motion` lo scroll è istantaneo e non ci sono transizioni.

## 9. Guida rapida per agenti

> Costruisci sezioni per CFM Palermo alternando bande `night` (#0f0e0d) e `ivory` (#f6f1ea). Titoli in serif di sistema, peso 400 e tracking negativo; il resto in system-ui. Unico colore d'azione: rosso #c8102e in pill da 48px. Eyebrow maiuscoli rovere #dcb784 sul nero e rossi sulla carta. Usa le foto in `assets/img/`, niente icone decorative.

## 10. Immagini

Le foto vengono dal profilo Instagram pubblico del centro, **@cfmpalermo**. Sono anteprime da 530–640px, ritagliate per togliere le scritte sovrapposte.

| File | Post di origine | Contenuto |
|---|---|---|
| `assets/img/sala-prove.jpg` | instagram.com/p/DEyTaWICWFp (13/01/2025) | Sala prove: gommapiuma, pannelli in legno, LED, batteria |
| `assets/img/studio-registrazione.jpg` | instagram.com/p/CV2UOZZrVu0 (04/11/2021) | Stessa sala vista dal lato del vetro di regia |
| `assets/img/reception.jpg` | instagram.com/p/DDMg90MC-My (05/12/2024) | Reception: parete rossa, logo-chitarra, divano |
| `assets/img/aula-lezioni.jpg` | instagram.com/p/CVSV10LA7Yj (21/10/2021) | Aula con postazione tastiere, monitor e amplificatore |
| `assets/img/aula-verde.jpg` | instagram.com/p/CXjLpFLOUMA (16/12/2021) | Parete verde con stampa dei Beatles |

Prima della pubblicazione servono il **consenso del centro** all'uso delle foto e, se possibile, gli originali in alta risoluzione: l'ideale è almeno 1600px di lato per l'hero.
