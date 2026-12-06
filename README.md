# Suno Forge

A writing canvas that turns your song into copy-ready Suno v6 fields: Lyrics with metatags, Style of Music, Exclude Styles, Generation settings, Title and v6 edit prompts. Your **local Ollama model** is the only AI involved. Everything else (parsing, rule checks, the Vocal and Space designers, the live outputs) runs offline inside one HTML file. Forge never connects to Suno.

## Install
Nothing to install. You need:
- **Chrome or Edge** (the folder saving and installed-font features need a Chromium browser).
- **Ollama** running on this PC with at least one model, e.g. `ollama pull qwen3:8b`.

## Run
**Easiest:** double-click **`Launch Suno Forge.bat`**. The first run also puts a **Suno Forge** shortcut on your desktop. In order, it:
1. Starts Ollama if it isn't running. If Ollama is running but blocking Forge, it restarts it so Forge is allowed.
2. Loads `qwen3.5:9b` into the GPU, so the first model action doesn't stall.
3. Starts the Forge Audio helper, once it's installed.
4. Opens Forge in Chrome, or Edge if Chrome isn't installed.

The console shows OK / START / SKIP / WARN / FAIL for each step, with a fix under any problem, and stays open if something failed. Every run is logged to `logs\launch.log`.

Options, run from PowerShell in this folder:
- `.\launch.ps1 -WhatIf`: shows what it would do and changes nothing.
- `-Model qwen3:14b`: loads a different model.
- `-NoBrowser`: doesn't open Forge.

**By hand:** double-click `suno-forge.html`.

Double-click `suno-forge.html`. The first time, a **setup screen** asks four things, and you can change any of them later:
1. **Level:** Beginner, Intermediate or Advanced
2. **Display size:** 100, 125 or 150%
3. **Look:** Console, or one of five late-night presets
4. **Connecting your model:** Forge checks that Ollama is running and that it allows this page, then lists your installed models and marks the best fit for your graphics card.

You can also skip the model. Every switch and check still works without it.

## First-time setup (once)
Browsers send pages opened from a file with an origin of `null`, and Ollama may refuse them. If setup says **"This page is blocked by Ollama"**:
1. Open PowerShell and run: `setx OLLAMA_ORIGINS "*"` (the setup screen has a Copy button for it)
2. Quit Ollama from the system tray, then start it again.
3. Press **Check again**.

## Levels
A level only hides machinery. It never removes it (Ctrl+K reaches everything) and never changes your song. Switch from the top bar or with **Ctrl+Shift+1/2/3**.
- **Beginner:** pick a genre, a feel and one line about the song, and your model writes the first draft. Steer it with big buttons (Catchier, Sadder, Shorter, Add a bridge, More human…) and ↻ on any line for three other ways to say it. **Copy to Suno** copies Lyrics, then Style, then Title.
- **Intermediate:** paste your own lyrics or start from a template. Each section gets an option strip (delivery, energy, band, rhyme, bars…), and there's a palette of sounds you can drag onto a section, plus song facts (key, tempo, time, chords, your instrument and range).
- **Advanced:** everything, including references, Lab, raw tags, generation sliders, edit prompts and the mix sheet.

## Use
1. **Write in the canvas.** Each section is a block. Click a line and type: Enter makes a new line, and Backspace at the start of a line joins it to the line above. Paste a whole song on an empty canvas and Forge splits it into sections. Section words like "Verse", "Chorus" or `[Bridge: whispered]` are picked up.
2. **Shape each section** with its option strip. The orange tag under the section name (e.g. `[CHORUS: BELTED, GRITTY, FULL BAND]`) is exactly what Suno gets, and it updates as you click.
3. **Drag a sound** from the palette or the Style card onto a section, then press **Rethink** (R). Your model reworks the lines around it, and Ctrl+Z undoes.
4. **Watch the Human checks** (x/4 on the Lyrics and Style cards). They flag the habits that make Suno sound like AI, such as stock phrases ("neon", "whispers"), lines too long to sing, sections with no delivery cue, vague Style adjectives, too many instruments, and a missing room sound. Each one has a one-click fix.
5. Press **Suggest** on the Style card (or **Analyze**, Ctrl+Enter) to have your model propose Style, Exclude, titles and edit prompts.
6. Copy each field into Suno (Alt+1…8, the jump rail, or **Next** in the top bar), or press **Save** (Ctrl+S) to write a song sheet plus a `.forge.json` file you can re-open.

## Import a lyrics file (0.8.0)
Drop a `.txt` or `.docx` anywhere on Forge, or use **Lyrics** at the top of the palette. Forge shows what's in the file and asks where it goes: **Replace**, **New song** or **Add to current** (keys R / N / A, Esc cancels). The text lands in the **Lyric sheet** above the song exactly as written, tags kept, nothing split. Edit it like Notepad. Ctrl+Z undoes an import.

## Analyze a song file (0.7.0)
Drop a WAV, MP3 or FLAC anywhere on Forge, or click **Audio** at the top of the palette. In a few seconds you get the key, tempo (with half/double choices), time signature, chord loops with roman numerals, loudness, and Style ideas measured from the audio, such as "four-on-the-floor kick" or "swung eighths". Nothing changes until you press **Apply** or **Apply all**, and Ctrl+Z undoes. The file never leaves your PC. Splitting into stems and pulling lyrics from vocals come in A12 milestones 2 and 3.

## Getting around
- **Ctrl+K:** find any option by name, e.g. "verse 2 whisper", "chorus energy 5", "template anthem", "look blue note".
- **J / K:** next or previous section. **P E A S H T B W** open a group on the current section, and **Esc** closes it.
- **R:** Rethink. **L:** Look. **Ctrl + / Ctrl −:** display size.
- **Hold Alt** to see every key on screen. **?** lists every shortcut.
- **F:** focus on one card. **Ctrl+[ / Ctrl+]:** fold the palette or the inspector.
- **Narrow windows:** the side panels become strips you click to slide in, and top-bar items that don't fit move into **⋯**.

## Configure
Open Settings with Ctrl+,
- **General:** Ollama address, model ("Currently loaded" or a pinned model), creativity, timeout, editable analysis instructions, max syllables, character limits, keep-names switch, and editable libraries, including the **AI-sounding words** list the Human check uses.
- **Advanced → inspector → Lab → Model instructions:** the prompt every rewrite, Rethink and draft uses.
- **Theme Studio:** look presets, layout skin (Console, Classic, Libretto, Cabinet), colors, background image, card styles, borders, fonts, and the readability check. **Embed a font file** makes a font work offline. For Fraunces, download it from fonts.google.com and embed the .ttf.
- **Layout:** the card order.
- **Files:** save folder, what gets written on Save, log level, Copy diagnostics, Download log.

## Troubleshoot
| You see | Cause | Fix |
|---|---|---|
| "This page is blocked by Ollama" | Ollama refuses pages opened from a file | `setx OLLAMA_ORIGINS "*"`, then restart Ollama |
| "Couldn't reach Ollama at …" | Ollama isn't running, or the address is wrong | Start Ollama, or fix the address in Settings → General |
| "No model is installed" | Ollama has no models | `ollama pull qwen3:8b` |
| "Ollama took too long" | A large model is loading for the first time | Analyze again, or raise Timeout in Settings |
| "The model's answer couldn't be read" | A small model broke the JSON format | Try again, or pick a larger model in Settings |
| Saves land in Downloads | No save folder chosen | Settings → Files → Save folder → Choose… |
| Headings show in Georgia | You're offline and Fraunces isn't embedded | Theme Studio → Embed a font file |

## Logs
There's no log file on disk; the log lives in the page. Use **Settings → Files → Copy diagnostics** (version, connection, settings, last 200 lines) or **Download log**. Raise the log level to DEBUG to see every Ollama request.

## Files in this folder
- `suno-forge.html`: the app
- `PLAN.md`: plan, amendments, status
- `DESIGN.md`: design system and decisions
- `SOURCES.md`: every Suno claim with its source tier
- `CHANGELOG.md`
- `KNOWN_ISSUES.md`
- `Songs\`: suggested save folder (Settings → Files → Save folder)
- `_tests\`: the headless-Chrome checks with a stand-in Ollama (`verify.py`, `reg.py`, `olmock.py`)
- `_archive\`: old mockups (A7, A10 M1), the 0.4.2 and 0.5.0 builds

## Tests
- Lyric import: `python3 mkfix_lyrics.py` once, then `python3 verify_import.py` (91 checks).
- `python3 _tests/verify.py`: layout, levels and model flows (Playwright + Chrome).
- `python3 _tests/mkfixtures.py _tests/audio` once, then `python3 _tests/verify_audio.py`: audio import and analysis (68 checks).
- `node _tests/accuracy.js "C:\path\to\songs"`: runs the analyzer on real songs (needs Node and ffmpeg). Put a `truth.json` beside them to score it.
