# Known issues — 0.8.0

## A14 · M1 (0.8.0)
- **The Lyric sheet doesn't feed the song yet.** Imported text stays in the sheet. To use it in the song today, copy it from the sheet and paste it into the canvas (Intermediate: "Paste your lyrics" → Split into sections). A deliberate step to send it is a decision for the next checkpoint.
- **Colors per import aren't painted yet (M3).** Every line already carries its import number; M3 paints the tints and makes cut/paste and Alt+↑/↓ carry the tag exactly. Today, a pasted block takes the tag of the line it replaces or the line above it.
- **The analysis panel is M2.** M1's dialog shows quick counts only, and Analyze still runs on the song, not on the sheet.
- **Save needs a song.** If only the Lyric sheet has text, Save says there's nothing to save yet. Ctrl+S works once the song has any lyrics.
- **The HTML/MD song sheet doesn't print the Lyric sheet yet.** The `.forge.json` does carry it.
- **.docx:** headers, footers, footnotes and comments aren't read. Numbered or bulleted lists come in without their numbers or bullets. Word's non-breaking hyphen comes in as a normal hyphen.
- **Not run on Grant's real files yet.** That's M4. Every check so far used generated fixtures in headless Chrome.

# Known issues — 0.7.0 (still apply)

## A12 · M1 (0.7.0)
- **Accuracy is proven on synthetic songs only.** It got 9 of 9 right on key, tempo, time and chord loops, but no real Suno track has been through it yet. The 10-song test from PLAN.md is still open. Until then, treat "sure" as a hint, not a guarantee.
- **Relative keys are the hardest call** (A minor vs C major use the same notes). Forge decides by the home chord (first and last chord, bass weight) and always shows the other one as "rel." so you can pick it.
- **Chords are major and minor triads only.** 7ths, sus, dim and slash chords show as the nearest triad. Songs with heavy distortion or no clear harmony can show "no repeating loop found".
- **Time signature is 4/4 or 3/4.** 6/8 usually reads as 3/4, and odd meters (5/4, 7/8) aren't detected.
- **Tempo assumes a steady beat.** Songs with tempo changes report one average tempo. The half/double buttons fix the common octave mistakes.
- **Mood and genre tags aren't in M1.** Those need neural models and come with the Forge Audio helper (M2/M3). The Style ideas here come from measurements only.
- **Loudness is measured after resampling to 22 kHz,** so it can read a fraction of a dB off a mastering meter.
- The verify suite has one timing-sensitive check from 0.6.0 that failed once in 5 runs here and passed on re-run.

# Known issues — 0.6.0 (still apply)

## A10 · M1 (0.6.0)
- **Not run against your real Ollama yet.** Every model flow (Rethink, moves, ↻ alternatives, Draft it, first draft, Suggest) was checked against a stand-in Ollama that returns fixed answers. How good the lyrics are depends on the model you pick, and that bake-off is still an open item in PLAN.md. Small models may break the JSON. Forge then says "The model's answer couldn't be read" and nothing changes.
- **First draft:** sections show as they finish, but you can only edit them once the draft is done. The design asked for editing as each one lands. **Esc** still keeps the sections already written.
- **Human checks read the text, not the audio.** In M1 there are 4 lyrics checks and 4 Style checks. Breathing-room targets, Exclude pairs, room tags per genre and the full blocklist logic come with M2.
- **Exclude** is still the plain field from 0.5.0. Pairing each exclude with a replacement is M2.
- **Section options follow a section by its position.** Templates and forms carry options with the sections they reuse. A brand-new section starts with default options.
- **Clearing a line and clicking away deletes the line.** Ctrl+Z brings it back.
- **Analyze replaces a genre you picked in the palette** with your model's genre. Pick the genre button again to put yours back.
- **Display size uses Chromium's CSS zoom.** Forge takes **Ctrl + / Ctrl −** for it. Ctrl+mouse-wheel is still browser zoom, and the two stack.
- **Rhyme letters compare spellings, not sounds** (see the rule-engine limits below), so treat them as a preview. **Rewrite to … with model** is the real rhyme pass.
- The 0.5.0 issues below still apply.

# Known issues — 0.5.0

## Unverified
- ~~Your real Ollama + a double-clicked page~~: **confirmed on wut-da-shop by Grant, 2026-11-15 17:44** (0.2.x). A full Analyze under 0.5.0 is still pending (see the A7 notes below).
- **Save folder (folder picker).** The code is in, but headless Chrome can't show the folder dialog, so it's untested. If it fails, saves fall back to Downloads, and the reason goes in the log.
- **Fraunces.** I've never seen it rendered: it loads from Google Fonts when you're online and falls back to Georgia offline. Embedding the font file fixes this permanently.

## Limits of the rule engine (heuristics)
- **Syllable counts** are estimates. English spelling fools them (e.g. "fire", "prayer").
- **Rhyme detection** compares end spellings, not pronunciation. "died / side" can show as different letters.
- **Splitting long lines** breaks at a comma or a joining word, and can produce three short lines.

## Behavior notes
- **When model output is kept:** results are kept only while the lyrics stay the same. Editing the lyrics and pressing Analyze replaces them.
- **Suno limits:** the character limits (1,000 for Style / 3,000 for Lyrics) are unofficial defaults, and you can change them in Settings.
- **Space hints** (width, depth, movement) are unverified as prompt words. The Mix sheet is the dependable part.

## M3 notes (0.3.0)
- **Preset values** (Balanced / Follow my tags / Loose) are Forge's own starting points, not Suno guidance.
- **Restore replaces everything.** It doesn't merge. Export first if you want both sets.
- **The save folder isn't included in backups.** Chrome doesn't allow folder permissions to be exported, so pick the folder again after a restore.

## A7 / Console notes (0.5.0)
- **Alt+1–8 still copies a field.** The A7 spec had those keys jump to cards, but copying was already established. Jumping goes through Ctrl+K or the rail.
- **Ctrl+[ / Ctrl+]:** fold a docked panel to its strip and dock it again (wide and mid widths). Where a panel can't dock, they open and close its slide-over.
- **Edge meters** only fill on cards with a character limit (Lyrics, Style, Exclude, Title). The other cards show an empty edge.
- **Unverified on wut-da-shop:**
  - real-Ollama Analyze under 0.5.0. The model code wasn't touched; only the model menu can now open from ⋯.
  - Fraunces rendering in Libretto and Cabinet. The checks used a stand-in serif.
- The earlier stand-in-Ollama suites (0.3.0 / 0.4.x) lived in old sessions and weren't re-run. 0.5.0 was checked with its own layout and interaction suite, plus a no-Ollama Analyze run.
