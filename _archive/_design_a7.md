
# A7 · Layout re-engineer + fast navigation (design handoff, 2026-11-15)
Mockup: `suno-forge-a7-mockup.html` (a layout proof, not app code). Look stays Apple-style with Graphite, Fraunces + Inter (the plan's decision, unchanged).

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
