

# A10 · M1 · Writing canvas (design handoff, 2026-11-17)
Mockup: `suno-forge-a10-m1-mockup.html`. It's a **proof, not app code**: the data is fake and nothing calls Ollama. The mockup controls sit bottom-right (click them, or press **M**).
- **Screens:** launch, then the canvas at Beginner, Intermediate and Advanced
- **States:** Ready, Empty, Drafting, Offline
- **Human readout:** a score (0–100) or a count of checks passed
- **Ollama on the launch screen:** Ready, Blocked, Not installed

Settled inputs, not reopened: Console skin, Fraunces + Inter, Lucide-style icons under the stranger test.

## Layout grammar
**Grant, 2026-11-17 00:14:** "the left panel is confusing the center panel, both are competing."
- **Root cause:** the lyrics appeared twice, raw on the left and as output in the center.
- **Fix:** one song, in one place.

| Region | Role | Size | Behavior |
|---|---|---|---|
| Top bar | Song name, **level switch**, Ollama status, Rethink (n), Copy all, Next field, Look, Ctrl+K, ⋯ | 46 px | Folds by priority: < 1180 drops the song name and Copy all · < 960 drops the wordmark text and model name · < 700 the level switch becomes a "Level ▾" menu, Rethink/Next go icon-only, the status bar keeps only the connection |
| **Palette** (left, was "Source") | Things to apply, no text to read: Sounds (draggable), Templates (10), Form, Rhyme, Genres. Advanced adds References, Direction, and "Paste lyrics into sections" | 264 px | `--sunken` surface, text-2 labels, **no accent**. Folded to a 44 px strip by default at Beginner, and at Intermediate when the song is empty (the canvas carries the start choices then) |
| Canvas | The song: CH 01 Lyrics (section blocks, edited in place), then the Suno fields in Suno order | fluid, max 880 | Jump rail (each chip jumps or copies) · container queries |
| Inspector (right) | Human · Analysis · Lab (Advanced only) | 340 px | Docked at Advanced. A 44 px strip at Beginner/Intermediate with a count of fixes on its badge. The Human readout on each card opens it |
| Status bar | Connection, characters used, Human scores, look and zoom, Alt hint | 26 px | Always visible |

- **Breakpoints** use the effective width (window ÷ display size):
  - ≥ 1480: both docks as the level dictates
  - 1180–1479: the inspector folds
  - < 1180: both are strips and open as slide-overs over a scrim
- **The scrim ignores pointer events during a drag,** so you can drag a sound from a slide-over Palette onto the canvas.

## Levels: what's visible (nothing about the song changes)
| | Beginner | Intermediate | Advanced |
|---|---|---|---|
| Palette | strip | open | open + References, Direction, Import |
| Song-wide moves bar (Catchier, Sadder, Happier, Shorter, Add a bridge, Make it rhyme, Simpler words, More human) | ✓ | — | — |
| Song facts (Key · Tempo · Time · Chords · Instrument · Range) | — | ✓ | ✓ |
| Section strip | Voice · Energy · Rewrite · Human | Performance · Energy · Arrangement · Structure · Human · Attached | + Lab |
| Line help ↻ (3 alternatives from the model) | ✓ | ✓ | — (raw tag edit instead) |
| Cards | Lyrics · Style · Title + "Copy to Suno" step button | + Exclude · Vocal | + Generation · Edits |
| Inspector | strip | strip | docked |

- Switching level re-renders and shows a toast ("nothing in your song changed").
- Ctrl+K reaches every option at every level. A level hides options; it never removes them.

## Section block (the core component)
**Anatomy:**
- a name in Inter caps
- the line count
- "Rethink pending" when it applies
- the option strip
- the live tag line in accent caps
- attached-sound chips
- the expanded group, if one is open
- the lines: number gutter · editable text · syllable count · ↻

**States:**
| State | Look |
|---|---|
| rest | `--base` surface, `--line` border |
| current | `--line-2` border |
| pending | `--acc-line` border plus "Rethink pending" |
| drop target | accent border, `--acc-soft` fill, dashed outline, text "Drop to add Pedal steel to Verse 2" |
| busy | skeleton lines plus a live line: model · what it's reworking · tokens · seconds · segmented bar · Esc |
| empty | dashed placeholder: Draft it · Write it myself · Remove |
| instrumental | solid placeholder, "Instrumental · 4 bars, no lines" |
| attach mode (keyboard) | numbered accent badges 1–9 on every section |

**Option strip:**
- **Depth is at most 1.** A strip button expands its group **in place** under the tag line. More than one section can be open at a time, and Esc closes the last one opened.
- **Stranger test applied:**
  - **Icon + live value word:** mic → "Belted" (vocals), guitar → "Full band" (instruments)
  - **Word + value:** Energy (5 ticks), Rhyme AABB · 8 bars
  - **Icon + word:** Human, plus a warning count when there's something to fix
  - **Icon-only**, because both pass the test: paperclip + count (attached), flask (Lab)

**Groups:**
| Group | Contents |
|---|---|
| Performance | Delivery · Texture · Backing · Range (Int+) |
| Energy | 1–5, plus Movement (Int+) |
| Arrangement | Band texture · "Leave out here" (writes "no …" into this section's tag only) |
| Structure | Rhyme with "Rewrite to ABAB with model" · Bars + Repeat · syllable target ± |
| Human | section checks, each with a fix |
| Attached | chips, plus "Add from Style" |
| Lab | raw tag (editing it unlinks the switches until Relink) · v6 edit prompt |

**Every switch rewrites the tag line live.** The changed tag flashes `--acc-soft` for 700 ms.

## Drag-to-section (Q4, as approved)
**Sources:** Style card chips and Palette Sounds, each with a grip.

**On drop:**
- The tag is added instantly.
- The section goes pending and the top-bar Rethink counter goes up by 1.
- The Style chip shows "↑ Chorus" (or "↑ 3 sections").
- A Palette sound that isn't in Style yet is copied into Style.

**Rethink** runs every pending section in one model call. The changed lines are highlighted, and Ctrl+Z undoes.

**Keyboard:** focus a chip → Enter → press a section number 1–9 → Esc cancels.

## Human score (A10 pillar)
**Shown in four places:**
- a readout in the Lyrics and Style card headers (word "HUMAN", value, a 10-tick bar in the semantic band color)
- the Human group on each section
- the Inspector Human tab (summary tiles, "to fix" list, passed list)
- the status bar

**Each check shows:**
- severity icon
- title
- source tier badge (COMMUNITY or OFFICIAL, per SOURCES.md)
- location
- a one-line "why"
- a one-click fix

**Fork, built both, Grant picks.** The plan says "score". My objection: a 0–100 number implies we measure the audio, but we only measure how the text is written. "4 of 8 checks pass" is honest and tells you what to do next.
- Mockup control **Human: Score / Checks passed** switches the readout everywhere.
- The Inspector tiles show both regardless.
- The footnote states what it measures and what it can't.

**Checks:**
- **Lyrics:** AI-sounding phrases, lines too long to perform (> target + 3 syllables), no performance cue, empty section, plus 4 passing checks
- **Style:** adjectives instead of sounds, more than 5 instruments, Style/Exclude contradiction, no room or imperfection descriptor

**Fixes cascade.** Dropping "string pad" fixes the contradiction **and** the instrument count.

## Launch screen
**Not a centered hero.** The left column is a 4-step setup and the right column is a live preview.

**Steps:**
1. **Level:** a radio card with who it's for, plus "Sees/Adds". Keys 1/2/3.
2. **Display size:** 100 / 125 / 150 %. This is whole-UI zoom (CSS `zoom`, which Chromium supports) and is persisted. The sample tag and lines render at the real size.
3. **Look:** the 6 presets.
4. **Connect your model:** three rows, each ✓ / ✗ / waiting:
   - Ollama running (link to ollama.com/download)
   - page allowed (`setx OLLAMA_ORIGINS "*"` with Copy, then restart Ollama)
   - pick a model
   - Check again re-tests.

**Model pick:**
- A browser can't read GPU memory, so Forge **asks once** (8 / 12 / 16 / 24+ GB).
- **BEST FIT** marks the recommended installed model.

**Footer and preview:**
- The footer is sticky: **Open the canvas ↵** and "Skip the model · rule-based checks only" (lands in the Offline state).
- The preview frame redraws for the chosen level, size and look. The grid underneath crosses out what this level hides.

## Looks: 5 night presets (A11, Grant 2026-11-17 00:18)
Brief: a late-night jazz/techno vibe, easy on the eyes.

**Night rules, all six looks:**
- text-1 ≈ 12:1, softer than Console's 14.9; never pure white on pure black
- accents desaturated
- accent fill limited to one primary button, the tag lines, edge meters and focus
- no gradients or glow
- the skin (density, squared corners, edge meters) stays Console

| Look | Vibe | bg / raised | Accent | text-1 | text-2 | text-3 | accent | ok | warn | danger | accent on well | on-accent | t3 on bg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Console | studio desk | #0B0C0D / #15171A | #FF7A2F | 14.9 | 7.3 | 4.9 | 6.9 | 9.3 | 12.1 | 6.0 | 7.7 | 7.4 | 5.4 |
| Blue Note | jazz · ink navy, brass | #0D1220 / #151D31 | #D9A85E | 12.2 | 6.7 | 4.7 | 7.8 | 8.2 | 9.9 | 6.3 | 8.9 | 8.5 | 5.2 |
| Smoke Room | jazz · warm charcoal, ember | #14110F / #1E1A17 | #D98A72 | 12.0 | 6.6 | 4.6 | 6.4 | 8.5 | 9.8 | 6.6 | 7.2 | 7.0 | 5.0 |
| Last Set | jazz→techno · deep teal, mint | #0B1615 / #132322 | #6FD0B4 | 12.0 | 6.6 | 4.8 | 8.8 | 8.5 | 9.6 | 6.3 | 10.3 | 10.0 | 5.4 |
| Warehouse | techno · graphite, soft acid | #0F1011 / #18191C | #A9C46A | 12.1 | 6.5 | 5.0 | 9.0 | 8.7 | 9.6 | 6.6 | 10.1 | 9.2 | 5.4 |
| Afterglow | techno · night slate, cyan | #0C1117 / #141B23 | #6EC3DD | 12.5 | 6.7 | 4.7 | 8.7 | 9.0 | 10.1 | 6.9 | 9.8 | 9.4 | 5.1 |

- WCAG ratios are computed on the card (`raised`) unless the column says otherwise. Palette text on `sunken`: text-2 7.2–8.2, text-3 5.1–5.6.
- **Every pair passes AA (4.5).**
- Warehouse text-3 was 4.5 and was raised to #858A83 (5.0).
- Semantic colors avoid each accent's hue (Warehouse "ok" is teal so it doesn't collide with the lime accent), and they're always paired with an icon.

## Tokens added
- `--pal-w:264px`, `--insp-w:340px`
- `--acc-line`
- `--warn-soft`, `--danger-soft`, `--ok-soft`
- `html[data-zoom=100|125|150]`
- `html[data-level=beg|int|adv]` with `.lv-beg` / `.lv-int` / `.lv-adv`
- `html[data-hs=score|checks]`
- `html.tips` (Alt overlay)

## Motion (Console timings)
| Transition | Duration | Curve | Reduced motion |
|---|---|---|---|
| Group expand in place | 160 ms, 4 px rise | (.2,0,0,1) | instant |
| Tag-line change flash | 700 ms `--acc-soft` | none | kept (it's a state cue) |
| Changed-line highlight after rewrite or Rethink | 1.6–1.8 s, then clears | none | kept |
| Skeleton shimmer | 1.4 s loop | linear | static |
| Busy segmented bar | live, driven by tokens | — | — |
| Popover / palette | 140 ms, 4 px rise + .985 scale | (.2,0,0,1) | instant |
| Slide-over | instant open; scrim | — | — |

## Four states
- **Empty:**
  - **Beginner:** 3 picks (genre grid of 12 with one-line sounds · feel · "what's it about") → Write my first draft / I'll write it myself
  - **Intermediate:** paste → "Split into sections", or a template grid; the Palette folds so the templates aren't shown twice
  - **Advanced:** a blank Verse 1 plus Add-section chips
  - The Inspector lists the 8 checks it will run.
- **Loading / Drafting:**
  - a step list with live tokens and seconds (read idea ✓ · Verse 1 ✓ · writing Chorus · …)
  - finished sections are editable as soon as they land
  - the Human readout shows "—" until the draft is done
  - Esc keeps what's written
- **Error / Offline:**
  - a banner with the cause and localhost:11434, and Retry · Fix setup (opens the launch screen at step 4) · Copy diagnostics
  - rule-based checks and every switch still work
  - Rethink, Draft and moves are disabled, with a "Needs your model" tooltip
- **Keyboard:**
  - Ctrl+K reaches every option by name ("verse 2 whisper" ↵ sets it)
  - Hold **Alt** for key badges on the current section's strip and the top bar; icon-only controls also get a label
  - `?` opens the sheet
  - J/K move between sections
  - P E A S H T B W open a group on the current section
  - Enter, then a number, attaches a sound
  - R runs Rethink, L opens Look
  - Ctrl+Shift+1/2/3 sets the level; Ctrl +/− sets display size
  - Ctrl+[ / ] folds the panels
  - Esc closes the top layer or cancels a model run

## Verified (headless Chrome, `verify.py`, 78/78, 0 page errors)
- **Layout:** 3 levels × 12 widths (2560 → 360): 0 elements past the edge, canvas ≥ 560 px at every width ≥ 900. 125% DPI at 1920 and 1536: 0 overflow. 150% display size: zoom applied, 0 overflow.
- **Interactions:**
  - a switch updates the tag live
  - drag Pedal steel → Verse 2 adds the tag and sets Rethink to 1
  - keyboard attach (Enter, 3) works
  - Rethink shows live status, then clears pending
  - a fix raises the Lyrics score; Style "Fix all" → 100
  - Ctrl+K "verse 2 whisper" ↵ sets it
  - Alt shows key tips; ? opens the sheet
  - launch Blocked → Check again → model list
- **Screens looked at:**
  - launch (Ready / Blocked)
  - each level at 1600
  - Beginner at 150% in Blue Note
  - all 5 night looks
  - Offline, Drafting, Empty at each level
  - Rethink running, Human panel, Alt overlay, Ctrl+K
  - 900 px with both slide-overs
  - 420 px
- **Not verified:** Fraunces. It isn't available offline here, so Lora stood in; the file loads Fraunces from Google Fonts like Forge does.

## Self-audit (caught and fixed before handoff)
1. Human summary bars rendered as black boxes, because the tile rule hit the bar `div`. Scoped to `.hsum>div`.
2. Inspector fix buttons squeezed the issue titles into 2–3 lines. Moved the button under the "why".
3. The level switch had signal-bar icons that failed the stranger test (Beginner's was a dot). Now words only.
4. "Human 0" and "📎 0" counts were noise. A count now shows only when it's above zero; same for the Rethink badge.
5. Alt overlay: labels on every strip button collided. Key badges now show only on the current section, and labels only on icon-only controls.
6. The top bar overflowed below 900 px. Added priority folding and a "Level ▾" menu below 700.
7. Slide-overs opened empty at < 1180 because the fold rule out-specified the overlay rule. Fixed.
8. Drafting showed real Chorus lines while the step list said "writing Chorus". The list and blocks now match, and Human shows "—".
9. Intermediate Empty showed templates in both the Palette and the canvas (the competing-panels problem again). The Palette now folds in that state.
10. Empty songs showed 4 Human issues. The Inspector now shows "Nothing to check yet" plus the 8 checks it will run.
11. On the launch screen the primary button was below the fold. The left column scrolls and the footer is sticky.
12. The mock Rethink made a line too long, worsening its own score. Rewrote the sample line.

## Decision log
| Decision | Rejected | Why |
|---|---|---|
| Palette replaces Source; lyrics only in the canvas | keep raw lyrics on the left | Grant: the two panels competed. One copy of the song ends it. |
| Palette on `--sunken`, text-2, no accent | same weight as canvas | Only the work gets accent. The palette reads as a tray. |
| Section groups expand in place (depth 1) | popovers / side drawer | The A10 rule. You see the tag change right under the switch. |
| Values as words in the strip ("Belted", "Full band") | category icons alone | The value is what you scan for. The icon only says which category. |
| Level switch in words | signal-bar icons | They failed the stranger test. |
| Display size = whole-UI zoom | per-token font scaling | One control that scales layout and type together, as A9 asked. |
| GPU memory asked once | auto-detect | A browser can't read VRAM. Guessing would give a wrong recommendation. |
| Night looks share the Console skin | 5 new skins | Grant asked for vibe, not layout. Color roles swap; density stays. |
| **Open fork:** Human readout as Score or Checks passed | — | Both built; Grant picks. |

## Open forks for Grant
1. **Human readout:** Score 0–100 (plan) or "4 of 8 checks pass" (my pick).
2. **Default look:** Console stays the default, or one of the night looks becomes it.
3. **Beginner display size:** keep 100%, or default Beginner to 125%.
