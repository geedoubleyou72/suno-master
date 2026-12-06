# Suno Forge: Design System (milestone 1)

The mockup is a **proof**, not app code. Its data is fake and it makes no calls to Ollama. The tokens live as CSS custom properties at the top of `suno-forge-mockup.html`.

## Layout grammar
| Region | Role | Size | Behavior |
|---|---|---|---|
| Toolbar | Model target, Ollama status, Copy all, Analyze | 52px | Always visible |
| Source dock (left) | Raw lyrics, working title, direction chips | 340px (260–520) | Drag to resize · Ctrl+[ collapses · width remembered |
| Canvas | Output cards **in Suno's own field order**: Lyrics → Style → Exclude → Generation → Title → Edits | fluid, max 880 | Sticky section rail to jump between cards |
| Inspector (right) | Analysis · Suggestions · Lab | 372px (260–520) | Below 1180px it slides over the page instead of taking a column · Ctrl+] |
| Status bar | Connection, last run, character totals, shortcuts | 28px | Always visible |

## Tokens (role-named)
- **Surfaces:** `--bg` → `--surface-sunken` (input wells) → `--surface-base` (docks) → `--surface-raised` (cards) → `--surface-overlay` (popovers, drawer)
- **Text:** `--text-1/2/3` · **Accent:** `--accent`, `--on-accent`, `--accent-soft`, `--accent-line`
- **Semantic** (used for state only, never decoration): `--ok`, `--warn`, `--danger`
- **Type:** Fraunces for the wordmark, card titles, big numbers and the empty-state headline · Inter for all UI text, with tabular figures for counts
- **Scale:** 11 / 12.5 / 14 / 16 / 20 / 34
- **Spacing:** 4-pt steps (4, 8, 12, 16, 24, 32, 48) · **Radii:** 12 panels/cards, 7 controls, 999 pills
- **Z-order:** dock 10 · toolbar 20 · popover 40 · drawer 50 · modal 60 · toast 70 · splash 90

## Accent rules
- **Accent may be used for:** the primary button, metatags in lyrics, focus rings, selected tab underline, toggles when on, meter fills, highlights on changed lines, model-sourced labels.
- **Accent is never used for:** body text, borders on resting cards, warnings or errors.
- **Default:** Lagoon. Brass, Ember and Cobalt can be picked live in Settings. On the light Paper theme each accent swaps to a darker variant so it stays readable.

## Contrast (WCAG, computed on card background)
| Theme | text-1 | text-2 | text-3 | accent | warn | danger | metatag on input well | text on accent |
|---|---|---|---|---|---|---|---|---|
| Graphite | 14.7 | 6.8 | 4.9 | 7.5 | 9.1 | 5.4 | 8.9 | 7.7 |
| Paper | 17.2 | 7.1 | 5.2 | 5.7 | 5.4 | 6.0 | 5.3 | 5.7 |
| Kammer | 13.8 | 7.7 | 5.0 | 7.4 | 9.2 | 5.3 | 8.5 | 7.8 |

The custom accents on Paper (Brass, Ember, Cobalt dark variants) measure 5.7–5.9 against white. Every pair passes AA (4.5).

## Motion
| What | Duration | Curve | Trigger | With reduced motion |
|---|---|---|---|---|
| Dock collapse/resize | 240ms | (.32,.72,0,1) | toggle | 120ms fade |
| Card reveal | 320ms, rise 6px | ease-out | render | opacity only |
| Popover | 240ms, scale .96→1 | spring (.34,1.36,.64,1) | open | 120ms |
| Settings drawer | 320ms slide | ease-out | Ctrl+, | 120ms |
| Copy confirm | icon → check, accent fill, 1.3s hold | — | click / Alt+N | same, no scale |
| Skeleton shimmer | 1.4s loop | linear | loading | static block |
| Splash | 3 status lines, ~340ms each, 380ms fade | ease-out | launch | 60ms per step |

## Four states
- **Empty:** headline, a 3-step explainer, Paste and Load sample buttons. The inspector lists what will be checked.
- **Loading:** skeleton cards, plus a determinate step list in the inspector with live text ("Asking qwen3:14b for style tags…"). Esc cancels.
- **Error (Ollama offline):** a banner with the cause, Retry, How to fix (the `setx OLLAMA_ORIGINS` command) and Copy diagnostics. Rule-based output still renders. Edit prompts show a "needs a model" state, and suggestions that came from the model are hidden.
- **Keyboard:** see the map below. Every element shows a visible accent focus ring, and `?` opens the shortcut sheet.

## Artist / style references (A1)
- **Source dock:** reference chips labeled Artist or Style, each with a weight. With two references, a blend slider appears. A new reference rescales the others.
- **References tab** (Ctrl+3): one card per reference with its source (from your Style DNA, or decoded just now by the model), Save to DNA, and Re-decode. Each trait row has a label, editable text and a routing switch.
- **Routing defaults:** sound traits go to Style; delivery and structure traits go to Tags; lyrical devices go to Ideas (shown in Suggestions, never written into your lyrics).
- **Name guard:** a note on the Style card ("1 artist name kept out of this text"), with a link to the "Keep artist names in output" setting, which is off by default.
- **Ollama offline:** references saved to Style DNA still apply. Unsaved ones show a "needs your model" card.

## Keyboard map
| Keys | Action |
|---|---|
| Ctrl+Enter | Analyze |
| Ctrl+Shift+C | Copy all |
| Alt+1–6 | Copy Lyrics / Style / Exclude / Generation / Title / Edits |
| Ctrl+1–4 | Inspector tabs (Analysis, Suggestions, References, Lab) |
| Ctrl+[ / Ctrl+] | Toggle docks |
| Ctrl+, | Settings |
| Esc | Close / cancel |
| ? | Shortcut sheet |

## Decision log
| Decision | Alternative rejected | Why |
|---|---|---|
| Cards follow Suno's field order | Title first | You copy top to bottom while filling in Suno; Title is the last and least important field. |
| Suggestions are applied by default; you Undo the ones you don't want | Accept each one | Most suggestions are rule fixes you'd always accept, so this saves clicks. The diffs stay visible. |
| Every suggestion is labeled Rule or with the model's name | No labels | You can see which advice is deterministic and which is the model's opinion. |
| Lab is its own tab, every item labeled Unverified or Likely dead | Mixed into Suggestions | Community tricks must never look like official behavior. |
| Error state still shows rule-based output | Block on error | The tool stays useful when Ollama is down. |
| Inspector slides over the page below 1180px | Shrink 3 columns | At 1024px, three columns left a 310px canvas. |
| Lyrics card caps at 52vh and scrolls inside | Full height | Keeps the Style card reachable. The section rail handles jumps. |
| A1: references are entered in the Source dock, and their traits are shown in an inspector tab | A separate canvas card | References are input and the trait sheet is analysis. The canvas stays copy-ready output only. |
| A1: each trait has a Style / Tags / Off switch | A single global toggle | Routing is per trait. A sax break belongs in a tag, while the organ belongs in Style. |
| A1: output that came from a reference is marked (dashed slots, dotted underline plus a REF badge on tags) | No marking | You can see what the reference contributed and turn that trait off. |
| A1: decoded references can be saved as "Style DNA" | Decode every time | Decoding takes a model call. Saved references work offline and give the same result every time. |

## Open items for milestone 2
- Fonts load from Google Fonts. For the offline promise, embed Fraunces and Inter as base64 woff2 (about 250KB).
- Can a double-clicked page reach Ollama, or does it need `OLLAMA_ORIGINS`? Verify on your machine.

---
# Milestone 1c additions (2026-11-14)

## Live sync engine
- All settings live in one object: Vocal, Space, references, Generation, Lab and Suggestions. `compose()` rebuilds Style, Exclude, Lyrics (tags), Generation, the Vocal summary and the Mix sheet from it on every change.
- **Feedback:** changed text flashes (1.3s) and the card shows "Updated + added − removed" for 4s.
- **Pins:** typing in an output pins that field. Switches stop overwriting it, and a "Pinned · resync" chip undoes the pin.
- **Undo:** Ctrl+Z steps back through settings changes (100 steps).

## Vocal card (A2)
- **Layers:** Gender (sets Suno's Vocal Gender) · Timbre · Register · Delivery · Emotion · Regional color · Texture. Together they make the vocal phrase that goes into Style's vocal slot.
- **Section vocal map:** delivery cue per section becomes a section tag. A backing-vocals toggle per section writes a (parenthesized echo). Duet mode adds a Lead A/B/Both column and writes the lead into the tag (r/SunoAI pattern).
- **Suno Voice switch:** drops vocal descriptors from Style and shows the Voices FAQ tip about Audio Influence.
- **Forge Persona bar:** pick · v# · ● Modified · Revert · Save as new · Save v(n+1). If a song uses an older persona version, an "updated · apply?" banner appears.

## Space card (A3)
- **Prompt hints** (labeled unverified): width, depth, movement, plus a "send to Style" switch.
- **Stage map:** 5 pan steps × 3 depth rows. Drag or arrow-key the stems around. The Mix sheet shows pan, level and reverb send per stem. Moving kick or bass off-center shows a warning, because low end usually stays mono. Section moves come from the vocal map cues.

## Library + documented output (A4)
- **Library** (Ctrl+O) has tabs for Songs, Forge Personas and Themes, with search, Open/Load/Apply, Duplicate, and Export (HTML / MD / JSON / all).
- **Saving:** Ctrl+S saves the next version and, by default, writes a styled HTML song sheet plus a .forge.json file. You can choose a save folder (Chrome's folder picker); without one, files download.
- **Song sheet sections:** Quick overview · Key details (copy-ready, in Suno's field order) · What to look out for · Risks · Condensed reference chart. Every rule is tagged with its source tier.
- **Re-opening:** opening a .forge.json file restores every control (verified: register, duet, depth and version all came back).

## Theme Studio (A5)
- **Linked palette:** from an accent seed and a tint seed in dark or light mode. Any of 11 roles can be unlinked and set by hand.
- **Background:** solid, two-tone, or an image (resized to 1920px, dim floor 35%, blur, fit, tint toward the accent).
- **Cards:** solid / hairline / raised / outline / translucent (55% opacity floor), radius, border width and opacity, shadow 0–3, density.
- **Fonts:** display / UI / lyrics pickers, installed fonts through Chrome's local-font access, size, lyric line height and letter spacing.
- **Readability guard:** 7 text pairs checked live, with one-click Fix (tested: 1 failing pair → 0).
- **Theme files:** themes save and export as files.

## Priority layout
| Width | Behavior |
|---|---|
| ≥1280 | 3 columns |
| 1000–1279 | Inspector overlays; Issues card joins the stack; Library/Copy-all buttons become icon-only |
| 720–999 | Source becomes a drawer ("Edit lyrics", ×); 1 column |
| <720 | Cards collapse to title + Copy (tap to expand; Lyrics and Style open); the sticky rail keeps every copy button reachable; Analyze is icon-only |
- Card order is configurable in Settings → Layout.

## Corrections applied (C1–C6)
- Variety is a slider (0 = keep your tags).
- Max Mode shows "more credits (not published)".
- Voice replaces Persona.
- Duration and My Taste were added.
- Character limits are labeled unofficial.
- Lab items show their source tier.

## Decision log (1c)
| Decision | Rejected | Why |
|---|---|---|
| One state object, outputs derived from it | Each control editing text directly | That's the only way every switch can update every output consistently. |
| Hand edits pin the field | Overwriting hand edits | Live sync must never destroy your typing. |
| Personas versioned, songs record which version they used | Silent propagation | You choose when an updated persona changes a song. |
| Translucent cards kept, with an opacity floor | Banning them | Your app, your call. The floor keeps the design rule's intent (readability). |
| Copy rail duplicated at every width | Copy only inside cards | When the window is narrow, copying shouldn't require scrolling. |


---
# M2 (0.2.0) notes
- **No mockup state switch:** states come from real events. Empty means no lyrics. Ready means rule results, plus model results once they arrive. Busy is a sticky progress strip in the canvas plus a step list in the inspector (no skeletons: the rule output is instant). Error is the model-step banner with the real cause.
- **Inspector tabs now read real data:** analysis numbers come from the rule engine, Suggestions mixes rule and model items (labeled), and References show decoded traits with what each one feeds into Style or tags.
- **Decision — instant rule output while the model works:** the alternative was skeletons. The cards are useful in under 100 ms, and model results arrive as live-sync updates with the usual highlight.

# A7 · Layout re-engineer + fast navigation (design handoff, 2026-11-15)
Mockup: `_archive/suno-forge-a7-mockup.html` (a layout proof, not app code). Look stays Apple-style with Graphite, Fraunces + Inter (the plan's decision, unchanged).

## Layout grammar
| Mode | Window width | Source | Output | Inspector |
|---|---|---|---|---|
| wide | ≥ 1480 | docked `clamp(272px, 21vw, 360px)` | `minmax(0,1fr)` | docked `clamp(320px, 23vw, 392px)` |
| mid | 1180–1479 | docked | fills | 44 px icon strip → slide-over (400 px) |
| narrow | 860–1179 | 44 px strip → slide-over | fills | 44 px strip → slide-over |
| compact | < 860 | bottom sheet (72vh) | fills | bottom sheet; bottom tab bar Source · Output · Inspector · Commands |

- The shell is a 5-track grid: `lstrip · left · canvas · right · rstrip`. A mode only changes track sizes. No element ever gets a fixed width wider than its track.
- Ctrl+[ / Ctrl+] in wide or mid: fold a docked panel to its strip (pinned per side). In overlay modes the same keys open or close the slide-over.
- A slide-over sits on a scrim. Click the scrim or press Esc to close it. Focus moves into the panel when it opens.
- Cards use **container queries**:
  - Generation goes from 2 columns to 1 below a 520 px card width.
  - The Vocal rows stack below 460 px.
  - Meters hide below 520 px.
- Cards are max 880 px wide and centered. The canvas gets 45vh of bottom padding so the last card can scroll to the top.

## Top bar priority
- **Always visible:** brand mark, Next-field copy, Analyze, Ctrl+K, ⋯
- **Folding order**, first to go first: 9 brand name → 8 Settings → 7 Suno model → 6 Library → 5 song name/Save → 4 Ollama model → 3 Copy all
- Then labels shrink: Analyze's kbd hint → the "Next:" word → the step counter → the "Analyze" text.
- A second pass restores any folded item that fits again, so there are no dead gaps.
- Folded items appear in ⋯ in priority order, plus "All commands".

## Navigation
- **Jump rail:** sticky. Each chip is jump + copy. Scroll-spy highlights the card at the reading line (jump bar + 48 px), and the rail auto-scrolls to keep the active chip visible.
- **Ctrl+K palette:** Jump to / Copy / Actions / Settings / Library. Fuzzy match, ↑↓, ↵ runs, Shift+↵ copies instead of jumping.
- **Focus mode:** F (or ⛶ on a card) shows one card at 1040 px. [ / ] move to the previous / next card, Esc exits back to the same card.
- Cards collapse via the chevron. The build persists that per card.

## Motion
| Transition | Duration | Curve | Reduced motion |
|---|---|---|---|
| Slide-over / bottom sheet | 240 ms | (.32,.72,0,1) | instant |
| Scrim | 240 ms | linear opacity | instant |
| Palette in | 140 ms | (.32,.72,0,1), 6 px rise + .985 scale | instant |
| Copy flash (card ring) | 700 ms | none | kept (state cue) |
| Jump scroll | smooth | browser | auto |

## Keyboard map (additions)
Ctrl+K palette · F focus · [ ] prev/next in focus · Alt+1–8 jump · Ctrl+[ / Ctrl+] panels · Esc closes the top layer (palette → popover → focus → slide-over)

## Tokens added
`--top-h:52px --strip-w:44px --status-h:26px --left-w --right-w --canvas-min:560px --card-max:880px --z-sheet:30 --scrim:rgba(0,0,0,.42)`

## Verified (headless Chrome, `a7.py`)
- 16 widths from 360 to 2560 px:
  - 0 elements past the edge
  - Analyze and Next always visible
  - output ≥ 812 px at every width ≥ 900 px (requirement: 560)
- 125% DPI at 1920 and 1536 physical: no overflow, output 860 / 913 px.
- Ctrl+K → "gen" → ↵ lands Generation 60 px below the top. That's 5 keystrokes; "≤ 3 from Ctrl+K" holds for actions with a 1-letter match.
- Focus mode, [ ], Esc, Ctrl+[ fold, mid slide-over, compact bottom sheet, 4 states: all pass, 0 page errors.

## Self-audit (caught and fixed before handoff)
1. **Docks:** overlay docks were sized to their 0-wide grid track (bottom sheet came out 2 px wide). Fixed with `grid-column:1/-1`.
2. **Jump scroll:** scroll-padding plus scroll-margin stacked, so a jump landed 124 px down. Fixed to land at 60.
3. **Scroll-spy:** it picked the wrong card near the end of the page. It now uses a reading line, scroll-driven, with a lock right after a jump.
4. **Top bar:** dropping the wide song pill left a 280 px gap. Added a restore pass.
5. **Status bar:** it clipped below 860 px. Its secondary items now hide there.
6. **Open item:** inspector tabs scroll horizontally in a 320 px dock and "References" clips. The build makes the tabs icon-plus-badge below 360 px.

## Decision log
- **Kept the horizontal jump rail; rejected a separate vertical section rail.** One fewer permanent strip. The rail already carries copy buttons.
- **Icon strips instead of hiding panels outright.** Badges keep issue and suggestion counts visible. A panel is one click away instead of a menu dive.
- **Bottom sheets plus a tab bar below 860 px; rejected stacked accordions.** The output stays primary and the source is one tap away.
- **The inspector slides over at mid width instead of squeezing the output.** The output is the work; the inspector is consulted.


# A7 · 3 directions (design proposal, 2026-11-15)
Mockup: `_archive/suno-forge-a7-directions.html`. It's the A7 mockup with a **LOOK** switcher at bottom left (or press **L** / **Shift+L**). The layout grammar, breakpoints, keyboard map and four states are identical in every look. Only tokens, component skin, signature moments and motion change. Typography stays Fraunces + Inter (settled); each look changes **where** Fraunces is used, not the pairing.

| | 1 · Console | 2 · Libretto | 3 · Cabinet |
|---|---|---|---|
| Idea | Each field's fill against Suno's limit **is** the card's left edge. Cards stack like a track list. | The song is typeset, not displayed. Tags hang in the margin like a libretto; suggestions are blue-pencil marginalia. | Every field is a catalogued specimen: numbered brass labels, double-ruled frames. Opt-in kammer identity. |
| Posture | Resolve / Ableton: dark, squared, dense (13px body, 46px top bar, 0 gap between cards) | Things / Bear: warm light paper, generous measure | Dark indigo studio, brass, parchment text |
| Surfaces | #0B0C0D → #070808 / #111214 / #15171A / #1E2125 | #ECE6DA → #F4EFE5 / #F3EEE4 / #FCFAF5 / #FFFFFF | #0E0F1C → #0A0B15 / #13142A / #191A34 / #232443 |
| Accent | Tally orange #FF7A2F | Blue pencil #2546A8 | Brass #CFA75A |
| Accent allowed | primary, focus, metatags, card-edge meters, rail fill, loading bar | primary, focus, section marks, marginalia rule, active rail underline | primary, focus, metatags, catalogue tags, active drawer pull, slider ring |
| Accent forbidden | body text, resting borders, warnings | body text, card numbers, warnings | body text, card borders, warnings |
| Semantic | ok #4FD18B · warn #F2D24B · danger #FF5C78 | ok #2E7438 · warn #8F5400 · danger #B3261E | ok #8FC27C · warn #EB9563 · danger #F06A78 |
| Fraunces | wordmark and Title field only; card titles go Inter caps | the lyrics, Style text, card titles (italic), suggestions, issues | card titles, subtitles (italic), issue heads, title alts |
| Radii | 3 / 4 / 4 (pills become squared chips) | 3 / 6 / 999 | 4 / 5 / 5 |
| Signature | edge meter · ticked faders (6×16 cap) · segmented loading bar · empty state shows the limits at zero | line numbers · margin section marks (brackets hidden on screen only; copy keeps them) · ruled empty page | "NO. 0n" labels · double-frame cards · "NO. 00 · AWAITING SPECIMEN" empty drawer |
| Motion | 90 / 160 / 200 ms, (.2,0,0,1); copy flash fills the edge meter | 280 / 340 ms, (.2,.7,.2,1); copy flash = 1.5px blue ring | 300 / 380 ms, (.22,.61,.36,1); copy flash = brass inner + outer ring |
| Reduced motion | all instant; copy flash kept as a state cue | same | same |

## Contrast (WCAG, on card background; computed)
| Look | text-1 | text-2 | text-3 | accent | ok | warn | danger | accent on input well | text on accent |
|---|---|---|---|---|---|---|---|---|---|
| Console | 14.9 | 7.3 | 4.9 | 6.9 | 9.3 | 12.1 | 6.0 | 7.7 | 7.4 |
| Libretto | 16.6 | 7.8 | 5.7 | 8.0 | 5.5 | 5.9 | 6.3 | 7.3 | 8.3 |
| Cabinet | 13.7 | 7.9 | 5.3 | 7.5 | 8.2 | 7.3 | 5.7 | 8.7 | 8.1 |

Libretto chrome on the page background (#ECE6DA): text-2 6.6 · text-3 4.8 · accent 6.7. Every pair passes AA.

## Verified (headless Chrome)
- 4 looks × 16 widths (360–2560): 0 elements past the edge, Analyze + Next visible, output ≥ 560 px at every width ≥ 1024.
- 125% DPI at 1536 and 1229 for each new look: no overflow. 0 page errors.
- Screens looked at: each look at 1600 ready, 1280 Generation, 1280 empty, 420 compact; Libretto error, Console loading.
- **Fraunces was not available offline in the check.** Renders used Lora as a stand-in; the file loads Fraunces from Google Fonts like Forge does.

## Self-audit (caught and fixed)
1. Console edge meter filled bottom-up, so a tall Lyrics card showed nothing in the first screen. Now it fills top-down.
2. Libretto at 420 px: the 78 px margin plus 17 px type wrapped every line. Below a 560 px card it drops to a 34 px margin and 15.5 px type.
3. Leftover duplicate fader rule in Console removed.
4. The overflow check flagged hidden docks mid-transition; it now waits out the 300 ms visibility delay. That was a test artifact, not a layout bug.

## Open forks
- Libretto is light only. A dark Libretto would need its own ladder.
- Whichever look wins becomes Forge's default theme; the other two ship as Theme Studio presets (Theme Studio already covers accent, cards, fonts and backgrounds).

## Decision (2026-11-15 19:08)
- **Console chosen** as Forge's default look. Rejected: Libretto (light only, lower density) and Cabinet (identity layer, better as an opt-in preset); A7 Graphite kept as a preset. Reason: Grant's pick. Console gives the most canvas to the work and makes field limits visible without reading numbers.

## Build notes (0.5.0)
- **Keyboard deviation from the A7 spec:** Alt+1–8 stays as copy. That shortcut was settled in M1 and is in daily use, and jumping is covered by Ctrl+K and the rail.
- **Skins are separate from color roles:** `html[data-skin]` carries density, shape and signature details, and the theme roles carry color. That lets Theme Studio mix any skin with any palette.
- **Inspector tabs** switch to icon + badge below a 380 px dock. The selected tab keeps its label. This closes A7 open item 6.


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

## Decision (Grant, 2026-11-17 00:47)
- **Human readout: checks passed** ("4 of 8 checks pass"). Rejected: the 0–100 score, because it implies audio measurement. The Inspector tiles keep the bar.
- **Default look: Console.** The 5 night looks ship as presets (A11 confirmed).
- **Beginner starts at 125% display size.** The other levels start at 100%. A size picked by hand always wins.
- The mockup was updated to these defaults and re-verified: 78/78, 0 page errors.

## Build notes (0.6.0, 2026-11-17)
- **Integrated into the 0.5.0 shell** rather than replacing it. The top bar, docks, strips, slide-overs, rail, cards, Ctrl+K and focus mode are the 0.5.0 code. The new components sit on top using the same role tokens, so every skin and look in Theme Studio still applies.
- **The song model** is `S.lyricsRaw` → `analyzeRules` → sections. Per-section options are in `S.sx[id]`, and delivery and backing echo reuse the Vocal card's section map, so the two can't disagree. A structural edit (template, form, add/remove, Enter/Backspace) serializes the sections and reparses them, and options follow by position.
- **The section tag** is built in `compose()` from the header cue, delivery, texture, backing, range, band, energy, movement, "no …", attached sounds, model cues, reference cues and Lab. A chosen delivery removes other delivery words. A raw tag replaces the whole tag until Relink.
- **Style elements** are `compose().els` (each Style slot split on commas). Removing one adds it to `S.styleDrop`, and palette sounds you add go to `S.styleAdd` (the formula slot "Added sounds"). Key, time and tempo from song facts become the "Key & time" and Tempo slots.
- **Human checks:**
  - **Lyrics:** clichés from the editable `cliches` library · line > target + 3 syllables · no delivery or texture word anywhere in the composed tag · empty section
  - **Style:** vague adjectives · more than 5 instruments · a Style element that matches an Exclude term · no room or texture word
- **Model calls** go through the existing `olChat` (streaming, `think:false`, idle timeout):
  - rewrite: `{sections:[{id,lines}]}`, with `keepLines` for one-line fixes
  - alternatives: `{alternatives:[3]}`
  - draft: `{title, style, sections}`, parsed while streaming to show sections as they land
- **Display size:** `html[data-zoom] body{zoom}`. Breakpoints use `innerWidth / zoom`, and `placePop` divides by zoom so popovers stay put.
- **Night looks** are built-in themes cloned from Console. `applyTheme` now also sets `--ok/--warn/--danger` when a look defines them.
- **Alt tips** use `data-kt` (not `data-k`, which Ctrl+K rows already use).

## A12 · Audio import (0.7.0)
- **Where it lives:** the first group in the palette (Audio), plus a strip button (waveform icon), plus drop-anywhere with a full-window overlay. Files only, so dragging a Style chip never triggers it. Ctrl+K: "Analyze a song file".
- **States:**
  - **idle:** a dashed drop zone
  - **work:** file name, a 6-step list and progress, and Stop. Esc also stops.
  - **err:** a red-outlined message with title, fix and file name, and the previous analysis is kept
  - **done:** a results panel
- **Results panel:** one row each for Key, Tempo, Time and Chords, laid out as label · value + confidence + choices · Apply / "in facts". Below them: the Bar map (Intermediate and up), 4 measured tiles (LUFS, LU range, groove, tuning), Style idea chips (toggle, then Add to Style), the primary Apply all, then the engine line and "Analyze another file".
- **Confidence words:** sure (≥ 75%, ok colour) · likely (≥ 50%, warn) · check by ear (< 50%, danger dot). These are words, not scores, matching the Human-checks decision.
- **Rule:** the analysis never writes to the song until you apply, and every apply is a single undo step.
