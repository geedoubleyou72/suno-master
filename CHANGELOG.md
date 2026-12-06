# Changelog

## 0.8.0 — 2026-11-24 (A14 · M1: lyric file import)
- **Import lyrics from a .txt or .docx file.** Use **Lyrics** at the top of the palette, the new strip button, Ctrl+K → "Import lyrics file", the import button on the empty canvas, or drop the file anywhere on Forge. You can pick or drop several files; Forge asks about each one in turn.
- **Forge asks every time where it goes**, after showing the file name, its encoding, a count of lines, stanzas, words and tag lines, and the first 10 lines:
  - **Replace** (R): the Lyric sheet becomes this file. Your song stays as it is.
  - **New song** (N): a fresh song with this file in its Lyric sheet. Ctrl+Z brings the old song back.
  - **Add to current** (A): added below what's already in the Lyric sheet, as the next import.
  - Esc or Cancel changes nothing.
- **Nothing is split and nothing is relabeled.** The text lands in the new **Lyric sheet** above the song exactly as written, with your tags kept. It's a plain text box: type, cut, paste and undo like Notepad. Fold, Copy and Clear sit in its header, along with a chip for each import.
- **Each line remembers which import it came from**, including through typing. The colors that show this come in M3.
- **The Lyric sheet is part of the song:** it survives a reload, saves into the `.forge.json` and comes back when you open the song. Ctrl+Z undoes any import.
- **.txt files:** UTF-8 (with or without BOM), UTF-16 (either byte order, with or without BOM) and Windows-1252 (older Notepad files). Windows line endings are converted, and trailing blank lines are dropped.
- **.docx files** are read inside the page with no add-ons. Each paragraph becomes a line, empty paragraphs become blank lines, and line breaks and tabs are kept. Table cells and text boxes come in as plain lines, a text box is read once (not twice), and deleted tracked changes are left out.
- **Clear messages for bad files:** old .doc, PDF/RTF/ODT/Markdown, password-protected, damaged, empty, binary, or too large (1 MB .txt, 25 MB .docx, 300,000 characters).
- **Drop routing:** .txt and .docx go to lyrics, audio still goes to the audio analyzer, and the drop overlay says which one will happen.
- **Tests:** `_tests/mkfix_lyrics.py` builds 13 lyric files with known text (including .docx files made by python-docx and by LibreOffice Writer) and 9 bad files. `_tests/verify_import.py` runs 91 checks.

## Launcher — 2026-11-17 (A13)
- **`Launch Suno Forge.bat`** (backed by `launch.ps1`) starts everything in one double-click:
  - Starts Ollama, or restarts it if it's blocking Forge, allowing Forge for that run only. It doesn't change Windows settings.
  - Warms `qwen3.5:9b`.
  - Starts the Forge Audio helper once it exists.
  - Opens Forge in Chrome or Edge.
  - Makes a "Suno Forge" desktop shortcut.
  - Shows one status line per step with a fix, and logs to `logs\launch.log`.
- **Switches:** `-WhatIf`, `-NoBrowser`, `-Model`.

## 0.7.0 — 2026-11-17 (A12 · M1: audio import, in-page analysis)
- **Drop a song file on Forge** (WAV, MP3, FLAC, OGG, M4A, Opus) anywhere on the window, or use **Audio** at the top of the palette, the new strip button, or Ctrl+K → "Analyze a song file". Nothing leaves this PC and no helper is needed.
- **What it finds:**
  - **Key** with a confidence dot (sure · likely · check by ear) and up to 3 alternatives. The relative major/minor is marked "rel.", because it uses the same notes.
  - **Tempo** with half · found · double buttons.
  - **Time** (4/4 or 3/4).
  - **Chords** as the main loop plus up to 2 more loops (e.g. verse vs chorus), with roman numerals and how much of the song each covers. A bar-by-bar map is under "Bar map" (Intermediate and up).
  - **Measured:** loudness (LUFS), dynamic range (LU), groove and tuning offset in cents.
  - **Style ideas from measurements,** e.g. four-on-the-floor kick, backbeat snare on 2 and 4, swung eighths, waltz time, warm/dark or bright tone, loud dense master, sparse arrangement. Hover a chip to see the number behind it.
- **Nothing is applied until you say so.** Each row has **Apply** (Key, Tempo and Time also feed Style), **Add to Style** takes the ideas you tapped, and **Apply all** does the lot in one step. Ctrl+Z undoes. A row shows "in facts" once it matches.
- **The analysis stays with the song:** it survives a reload, is saved in the `.forge.json`, and shows as "Reference audio" in the song sheet (HTML and MD).
- **Clear messages for bad files:** not audio, can't decode, over 400 MB, under 10 s, over 20 min, silent. **Stop** or **Esc** cancels a run. The previous analysis is kept when a new file fails.
- **Engine:** Forge DSP 1.0, built into the HTML and running in a background worker, so the page never freezes. A 3-minute WAV takes about 4 s in the test Chrome. It replaces Essentia.js, which couldn't be downloaded in this build (see PLAN.md, A12 fork). It uses no third-party code, so no AGPL notice is needed when you share Forge.
- **Tests:** `_tests/verify_audio.py` (68 checks) and `_tests/mkfixtures.py`, which builds 9 synthetic songs with known answers plus 3 bad files. `_tests/accuracy.js` runs the same engine on any folder of real songs via Node and ffmpeg.

## 0.6.0 — 2026-11-17 (A10 · M1: writing canvas)
- **One song, in one place.** The lyrics now live only in the canvas as **section blocks** you edit in place: click a line and type, **Enter** splits a line, **Backspace** at the start of a line joins it to the one above, ↑ ↓ move between lines, and pasting several lines adds them as lines. The raw lyrics box on the left is gone (Grant, 00:14: the two panels competed).
- **Every section has its own option strip.** Changes stay in place, with no menus inside menus:
  - **Performance:** delivery, texture, backing, range
  - **Energy:** 1–5, plus movement
  - **Arrangement:** band size, plus "leave out here"
  - **Structure:** rhyme, bars, repeat, syllable target, and **Rewrite to ABAB with model**
  - **Human:** this section's fixes
  - **Attached:** sounds you dropped on it
  - **Lab** (Advanced): raw tag (unlink / Relink) and a per-section v6 edit prompt that feeds the Edits card
  - **Rewrite** (Beginner): one-click section moves
- **Every switch rewrites the section tag live.** The tag under the section name is exactly what Suno gets, and it flashes when it changes. A delivery you pick replaces other delivery words from the model or references, so the tag can't say "whispered" and "half-spoken" at once.
- **Levels** (top bar, or **Ctrl+Shift+1/2/3**). A level hides machinery and never removes it: Ctrl+K reaches every option at every level, and switching never changes your song.
  - **Beginner:** Lyrics, Style and Title, a song-wide moves bar (Catchier · Sadder · Happier · Shorter · Add a bridge · Make it rhyme · Simpler words · More human), ↻ line help (3 alternatives from your model), and a **Copy to Suno** button that steps Lyrics → Style → Title. Starts at **125%** display size.
  - **Intermediate:** adds the Palette, song facts (Key · Tempo · Time · Chords · Instrument · Range; key, time and tempo feed Style), Exclude, Vocal, and the full option strip.
  - **Advanced:** adds Generation, Edits, Space, the Issues card, raw tag editing, and the inspector docked open, with References and Lab.
- **Palette** (left, replaces Source). Things to apply rather than text to read:
  - **Sounds:** drag one onto a section
  - **Templates:** 10 song shapes. They keep your existing lines, write repeated choruses out in full, add empty placeholders for missing sections, and keep any unused sections at the end.
  - **Form**
  - **Rhyme for every section:** each line shows its end-sound letter, amber when it breaks the scheme
  - **Genres:** 12, each of which sets Style and adds its sounds to the palette
  - **Advanced only:** References, Direction and Paste-lyrics-into-sections
- **Drag to a section.** Drag a Style chip or a palette sound onto a section. The tag updates at once, the section shows "Rethink pending", and the top-bar **Rethink (n)** runs every pending section in one model call. Changed lines are highlighted, and **Ctrl+Z** undoes. A palette sound that isn't in Style yet is copied into Style. Keyboard: focus a chip, press **Enter**, then the section's number.
- **Style card chips.** Each Style element is a chip showing its kind (genre, instrument, room…). Drag it to a section, remove it from Style with ×, or see "↑ Chorus" where it's emphasized. **Suggest** asks your model to read the lyrics, same as Analyze.
- **Human checks** (your pick: checks passed, not a score). The Lyrics and Style cards each show **x/4**, and the status bar shows "Human · x of 8 checks pass". The inspector's **Human** tab lists each problem with its source tier, where it is, why it matters, and a one-click fix; **Fix all** fixes everything in one card.
  - **Lyrics:** AI-sounding words · lines too long to perform (over target + 3 syllables) · no performance cue in the tag · empty sections
  - **Style:** adjectives instead of sounds · more than 5 instruments · Style vs Exclude contradiction · no room or imperfection named
  - **The AI-word list is yours:** Settings → General → Libraries → AI-sounding words. Every model rewrite is told to avoid it. This is the M1 slice of the Human-sound engine; the full engine is M2.
- **Your model in the canvas**, all through your local Ollama:
  - Rethink
  - section and song moves
  - ↻ line alternatives
  - **Draft it** for an empty section. An empty chorus can instead copy the first chorus, no model needed.
  - **Write my first draft** (Beginner: genre, feel and one line about the song). The sections fill in as they finish, with live tokens and seconds.
  - **Esc** stops any model run and keeps your song (a stopped draft keeps the sections already written).
  - Advanced → Lab → **Model instructions** edits the rewrite prompt.
- **Empty canvas per level:**
  - **Beginner:** three picks, then draft
  - **Intermediate:** paste and split, or pick a template
  - **Advanced:** a blank Verse 1 (Ctrl+V on an empty song splits pasted lyrics into sections)
- **Offline mode.** When Ollama doesn't answer, the canvas shows a banner with the cause and **Retry · Fix setup · Copy diagnostics**. Every switch and rule check keeps working, and model buttons say "Needs your model". Forge checks again every 20 s and tells you when Ollama is back.
- **Setup screen** on first run (Ctrl+K → "Set up…", or **Fix setup**), in four steps:
  1. **Level:** keys 1/2/3
  2. **Display size:** 100 / 125 / 150%, whole-UI zoom. A size you pick yourself always wins.
  3. **Look**
  4. **Connect your model:** running · page allowed (with the `setx OLLAMA_ORIGINS "*"` fix and Copy) · pick a model. Forge asks your graphics memory once and marks the **BEST FIT** installed model.
  A live preview redraws for your choices.
- **5 late-night looks** on the Console skin (A11): **Blue Note, Smoke Room, Last Set, Warehouse, Afterglow**. Console stays the default. Every text and accent pair is at least 4.5:1 on cards. Pick one from the top-bar **Look** (L), the setup screen, Ctrl+K or Theme Studio.
- **Keys:**
  - **J/K:** move between sections
  - **P E A S H T B W:** open a group on the current section
  - **R:** Rethink
  - **L:** Look
  - **Ctrl +/−:** display size
  - **Hold Alt:** key badges on the top bar and the current section (icon-only buttons get their label)
  - **Esc:** closes the last open group
  - **Ctrl+1–5:** inspector tabs (Human · Analysis · Ideas · Refs · Lab)
- **Ideas tab** (was Suggestions). Line changes from the rules or the model apply to your song with **Apply** (Ctrl+Z undoes) instead of silently rewriting the output.
- **Kept from 0.5.0:** Vocal designer and Forge Personas, Space and the mix sheet, the Generation presets and formula, the Library, song sheets, backup and restore, Theme Studio, focus mode, the card order, the jump rail and Ctrl+K.
- **Verified** (headless Chrome, `_tests/verify.py` and `_tests/reg.py` with a stand-in Ollama): **85/85 checks, 0 page errors**.
  - 3 levels × 12 widths (2560 → 420): 0 elements past the edge, and the canvas is at least 560 px wide at every effective width of 900 or more
  - 125% DPI at 1920 and 1536, and 150% display size: 0 overflow
  - every interaction listed above, plus the 0.5.0 Vocal, Generation, Space, Library, export, backup and Settings paths

## 0.5.0 — 2026-11-15 (A7: layout re-engineer + Console look)
- **Console is the new default look:** dark, squared and dense. Each output card's left edge is a meter showing how full that field is against Suno's limit (Lyrics, Style, Exclude, Title). It turns red over the limit, and the jump-rail chips carry the same meter. Card titles are labeled CH 01–08, sliders are ticked faders, and the loading bars are segmented. Empty Forge shows every field's limit at zero.
- **Your old look is one click away.** Graphite, Paper and Kammer are unchanged in Theme Studio, plus two new presets, **Libretto** (warm paper, typeset lyrics with line numbers) and **Cabinet** (indigo + brass specimen labels). If you were on the untouched built-in Graphite, Forge switched you to Console once. Custom themes are left alone.
- **Theme Studio → Look → Layout skin** (Console · Classic · Libretto · Cabinet) applies any skin on top of any colors.
- **The layout adapts to window width:**
  - **1480 px and wider:** all three panels side by side.
  - **1180–1479 px:** the inspector folds to an icon strip with counts and slides in over the output.
  - **860–1179 px:** both side panels are strips.
  - **Under 860 px:** bottom tabs (Source · Output · Inspector · Commands) with bottom sheets.
- **Top bar:** Analyze, Next-field copy and Ctrl+K never leave. Everything else folds into **⋯** one item at a time and comes back as soon as there's room.
- **Ctrl+K command palette:** jump to a card, copy a field (**Shift+↵** copies instead of jumping), run any action, switch look, open a setting or a saved song.
- **Focus mode:** **F** (or the ⛶ on a card) shows one card. **[ ]** move between cards and **Esc** returns to the same card.
- The jump rail highlights the card you're reading. Cards collapse with their chevron, and Forge remembers that per card.
- **Ctrl+[ / Ctrl+]** fold a docked panel to its strip and dock it again. Where a panel can't dock, they open and close its slide-over.
- Verified in headless Chrome:
  - 4 looks × 16 widths: 0 overflow
  - 125% DPI: 0 overflow
  - 22/22 interaction checks
  - Analyze without Ollama falls back to rule-based results
  - 0 page errors

## 0.4.2 — 2026-11-15 (speed + decode fix)
- **Measured on wut-da-shop** (qwen3.6:35b decoding one artist, with only 13 of its 22 GB in VRAM):
  - with thinking: about 2,760 thinking chunks first, so 49 s before any JSON and 53 s total, and it returned just **1 of 8 traits**
  - with `think:false`: 37 s, all 8 traits, valid JSON
- **Thinking is off by default** (`think:false`). Turn it back on in Settings → General → Let the model think. If a model rejects the setting, Forge retries without it and remembers that model.
- **The live meter shows thinking** ("thinking 240 · 12 s"), so a reasoning model no longer looks stuck on "loading".
- **A failed reference decode no longer stops the analysis.** Forge retries once. If it still fails, the analysis finishes without that reference, and the References tab shows why and asks you to retry.
- A model that thinks but never answers now gives a clear error instead of an unexplained JSON failure.
- Verified against the stand-in Ollama: 8/8 new checks, plus menu 8/8, 0.4.0 14/14 and 0.3.0 24/24, with 0 page errors.

## 0.4.1 — 2026-11-15 (fix)
- **Model menu was still the mockup's.** It listed fake models and its Re-check button did nothing. It now shows your real installed models and marks which one is loaded. Picking one pins it, and **Use currently loaded** follows whatever model Ollama has loaded.
- **Re-check Ollama** works now. It reports the version, the active model, and whether that model is loaded.
- **New: Load now.** It warms up the selected model so the first Analyze doesn't wait on loading.
- The top bar no longer shows a fake "qwen3:14b loaded" before the first check.
- Verified against the stand-in Ollama: 8/8 menu checks, plus 0.4.0 at 14/14 and 0.3.0 at 24/24, with 0 page errors.

## 0.4.0 — 2026-11-15 (A6, items 2 + 3)
- **Live Ollama progress:** model calls now stream. The busy strip shows tokens and elapsed time. The Analysis panel shows the model, its phase ("loading model / reading prompt" → "writing"), token count, seconds, tok/s and the last bit of model output.
- **Esc cancels instantly**, even while the model is still loading (measured at 73 ms).
- **Timeout is now idle time.** It counts time with no output from Ollama, not the whole run, so long answers aren't cut off. A stream that stalls still fails cleanly with a "timeout" banner. An error sent inside the stream shows as an HTTP error.
- **Step copy:** the new **Next: Lyrics 1/4** button, or Ctrl+Shift+C, copies Lyrics → Style → Exclude → Title one field at a time and then wraps back to Lyrics. It resets on Analyze or after 2 minutes idle. **Copy all** still copies everything in Suno order.
- Verified against a stand-in streaming Ollama: 14/14 checks, plus the 0.3.0 regression suite 24/24, 0 page errors.

## 0.3.0 — 2026-11-15 (M3: config layer)
- **Generation presets:** one-click chips above the sliders. They set Weirdness, Style Influence, Variety, Duration, Max Mode and My Taste together. There are three Forge starting points (Balanced, Follow my tags, Loose), plus **Save current** for your own presets, which you can delete. The preset matching the current settings is highlighted.
- **Style formula** (Settings → Layout): change the order Style is assembled in, and turn off any of its 11 slots. **Fit to Style limit** (off by default) drops slots from the bottom of the list until Style fits. Dropped slots show as a "Trimmed" chip on the Style card.
- **Full backup** (Settings → Files → Backup): Export everything writes songs, personas, themes, Style DNA, libraries, presets, settings and embedded fonts/background image to one `.forge.json`. **Restore** shows what's in the file, then replaces everything after a two-click confirm. Backup files opened through the Library are sent to the restore panel.
- Verified in headless Chrome, 24/24 checks, 0 page errors. Export → wipe → restore gives byte-identical settings, and the embedded font is restored.

## 0.2.0 — 2026-11-15 (M2: real wiring)
- **Rule engine:** parses your real lyrics into sections. Plain headers, `[Verse 2: cue]` and choruses detected from repeated stanzas all work. It counts syllables, works out rhyme schemes from end sounds, and finds the hook. It flags long lines, parentheses that Suno would sing, artist names and negatives in your direction, and a missing or over-repeated chorus.
- **Ollama:**
  - checks `/api/version`, `/api/ps` and `/api/tags`, using the currently loaded model unless you pin one
  - the analysis and reference decoding come back in a fixed JSON format
  - timeout and Esc-to-cancel
  - tells "blocked" (Ollama running but refusing the page) apart from "unreachable"
  - model output is checked, and artist names are stripped from it
- **Analyze flow:** rule results appear instantly. Model results then merge in live, with a progress strip and step list. On failure you get a plain-language banner with the cause, and the rule-based output stays.
- **References:** artist names in direction chips move into references automatically. New references are decoded by your model; saved Style DNA works offline.
- **Suggestions:** both rule and model suggestions are applied in the output and can each be undone or re-applied. Slider suggestions give way as soon as you move a slider yourself.
- **Edit prompts:** "Add" sends your words to the model, which rewrites them as a v6 edit.
- **Saving:** the save folder is remembered between sessions, and Chrome asks again for permission when needed.
- **Libraries:** editable lists for genres, instruments, vocal descriptors, delivery cues, section words, Style DNA and your own Lab techniques.
- **Fonts:** Inter is embedded so it works offline. Any font file can now be embedded too.
- **Logging:** an in-page log with levels, Copy diagnostics and Download log.
- **Removed:** the mockup state switcher and all sample data in the live paths. "Load a sample song" remains.
- Data saved by the old mockup is ignored. Themes carry over.

## 0.1c — 2026-11-14 (mockup)
- Vocal, Space, Library, Theme Studio, live sync and the priority layout. See DESIGN.md.
