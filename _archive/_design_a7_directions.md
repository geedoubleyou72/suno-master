

# A7 · 3 directions (design proposal, 2026-11-15)
Mockup: `suno-forge-a7-directions.html`. It's the A7 mockup with a **LOOK** switcher at bottom left (or press **L** / **Shift+L**). The layout grammar, breakpoints, keyboard map and four states are identical in every look. Only tokens, component skin, signature moments and motion change. Typography stays Fraunces + Inter (settled); each look changes **where** Fraunces is used, not the pairing.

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
