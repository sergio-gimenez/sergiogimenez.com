# sg. — brand guide

Source of truth for sergiogimenez.com and anything else that carries the sg. mark (slides, invoices,
PDFs). Decided over two rounds in November 2026; the boards are `tablero-ronda-1.html` and
`tablero-ronda-2.html` in this folder.

## Identity

One brand: sg. is Sergio. Research, writing, projects and travel live under it. There is no public
services section for now; the system is built so a sub-brand for client work can be added later by
changing the name, not the visual system.

### Concept: the log

The site is a log. Every entry, technical or personal, is a line in it, and there are two kinds:

- **Articles:** evergreen longform and the day-by-day travel blogs (category `articles`). The
  Articles page filters them by kind: All, Technical, Travel. Trip days are Travel; any other post
  is Technical unless its front matter sets `kind: "travel"`.
- **News:** life updates: research stays, prizes, project milestones (category `updates`).

```mermaid
flowchart LR
    log["sg. log"] --> articles["Articles<br/>evergreen longform"]
    log --> news["News<br/>life updates: research stays, prizes"]
    articles -- "visual: featured image or pares; a trip collapses into one card" --> entry["log entry<br/>header + title + visual"]
    news -- "visual: photo" --> entry
```

### Motto

> Happiest where networks, sysadmin and software engineering meet. Open source believer.
> Off the keyboard: guitar, hiking, climbing, running and long trips.

Shown under the name on the home page. The site's meta `description` can be a shorter variant; it
is not required to match.

### Voice

- First person, plain and specific. Say what happened, with the real names of places, tools and
  people.
- English is the main language; posts may carry `es` and `fr` translations.
- No emojis in titles, bios or navigation.
- Avoid stock phrases ("passionate about", "deep dive", "journey").
- Technical and personal posts share one voice. A travel day can include the broken Ethernet cable;
  an article can mention where it was written.

## Symbol

The mark is a terminal cursor after `sg`. It has two states:

| State  | Mark  | Where                                                                    |
| ------ | ----- | ------------------------------------------------------------------------ |
| Active | `sg▍` | Website header. The block blinks; static under `prefers-reduced-motion`. |
| Rest   | `sg_` | Paper and static media: invoices, PDFs, slides, email signatures.        |
| Icon   | `sg▍` | Favicon and app icons, with a static block. At 16 px the block reads better than the underscore. |

- Set in IBM Plex Mono SemiBold, tracking −0.04 em. Cursor in `--orange`, letters in `--ink` (or
  `--paper` on dark grounds).
- Cursor block: 0.5 em wide, 0.8 em tall, sitting on the baseline. Underscore: 0.5 em × 0.11 em.
- Favicon: ink rounded square (radius 22 %), paper letters, orange block.
- Clear space: the height of the `s` on every side.
- Rejected in round 2: the `s–g` link mark, the stack icons and `sg.` with pairs. Do not bring them
  back as alternates.

## Colour: Patch panel

The four T568B Ethernet pairs (orange, green, blue, brown) on steel grey. Orange is the only accent.
Green, blue and brown appear only in the pares graphic, diagrams and tags, where they tell flows apart.

| Token       | Light     | Dark      | Use                                         |
| ----------- | --------- | --------- | ------------------------------------------- |
| `--paper`   | `#F4F4F1` | `#161B21` | Page background                             |
| `--surface` | `#FFFFFF` | `#1E242B` | Cards, code blocks                          |
| `--ink`     | `#1C232B` | `#E9EBED` | Text, mark letters, diagram strokes         |
| `--muted`   | `#5E6670` | `#9AA3AD` | Secondary text, log headers                 |
| `--line`    | `#DADCD8` | `#313942` | Rules, borders                              |
| `--orange`  | `#C8641E` | `#E88A44` | Cursor, highlights, graphics. Not body text in light mode |
| `--link`    | `#9E4E18` | `#F0A060` | Links and inline accents in text            |
| `--green`   | `#3C8A55` | `#6DB585` | Pares, diagrams only                        |
| `--blue`    | `#2C64A8` | `#6E9FD8` | Pares, diagrams only                        |
| `--brown`   | `#7A5A3E` | `#B58E6A` | Pares, diagrams only                        |

Contrast (WCAG): ink on paper 14.4 (light) / 14.5 (dark); muted 5.3 / 6.8; link 5.4 / 8.2.
Light-mode orange on paper is 3.6, so use it only for marks, graphics and large text, and use
`--link` for text. White on orange is 4.0: badges on orange take ink text, or bold text at 18 px or more.

## Type: RFC

| Role                                        | Face                    | Notes                            |
| ------------------------------------------- | ----------------------- | -------------------------------- |
| Display: name, titles, headings             | IBM Plex Mono SemiBold  | tracking −0.02 em                |
| Log headers, labels, tags, code             | IBM Plex Mono Regular   | tabular figures                  |
| Body text                                   | IBM Plex Sans Regular   | 17–18 px, line height 1.6, ~65 ch |

All three come from the same family and are available on Google Fonts and as self-hostable files
(OFL). Self-host on the site.

## Log header

Every entry opens with one line in Plex Mono, `--muted`, with the key field in `--link`:

```
travel    2026-03-26 · Day 7 · Gochas, NA · 24.86°S 18.81°E
article   2026-10-09 · 6G-RUPA
```

- Date is ISO `YYYY-MM-DD`.
- Travel entries: `Day N`, place, ISO country code, coordinates of the place (town level, two decimals).
- Articles: the main tag. No place, because posts don't record one.
- Trips are listed in `data/trips.toml` (series name → title, base place, country, coordinates and
  the offset from `series_order` to the day number). Days inherit the base; a post that happened
  elsewhere sets its own `place` and `coords` (Dakar and Saint-Louis days in Senegal 2025).

## Visuals

- **Travel photos:** full bleed, no filters, no frame, cropped 16:10 in cards.
- **Articles without a photo:** the pares graphic: four traces in the pair colours crossing the
  thumbnail, with the tag in `--link`. Generated, nothing to design per post.
- **Diagrams inside posts:** boxes and labelled arrows, Plex Mono labels, strokes in `--ink`, the
  highlighted path in `--orange`. Every arrow says what crosses it.

## Home and navigation

```mermaid
flowchart TB
    nav["Header: sg▍ Sergio Giménez · Now · Articles · News · Projects · About · CV"]
    hero["Profile: photo · name · motto · email/github/bluesky/linkedin/mastodon"]
    feed["Log: one chronological feed<br/>consecutive days of one trip collapse into a series entry<br/>(e.g. Namibia 2026 · 10 days)"]
    foot["Footer: Research · All posts · Buy me a coffee · RSS"]
    nav --> hero --> feed --> foot
```

- Profile hero as today: centred photo, name in Plex Mono, motto, links.
- One log. A trip shows up once in the home feed as a series entry; its days live on the series page.
- Menu cut from seven entries to six; Research moves to the footer.

## Decided while building

- Custom Hugo theme in `layouts/` (Blowfish removed). Search is Pagefind, built in CI after Hugo.
- Navigation reads `Now / Articles / News / Projects / About / CV`, plus `search` and the theme toggle.
  Now and the CV are the exceptions to four entries: Now leads, as it did before the redesign,
  and the CV is there because the site is also a professional card. There is no
  travel category: trip logs are Articles, under the Travel filter.
- `/posts/` is the full archive by year; the home, Articles and News pages are the card log.

## Open

- Invoice/PDF template with `sg_`.
