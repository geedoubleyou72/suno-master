# Suno Forge

A single-file writing canvas that turns a song into copy-ready Suno v6 fields: lyrics with metatags, Style of Music, Exclude Styles, generation settings, title and v6 edit prompts. A local Ollama model is the only AI involved. Forge never connects to Suno.

## What it does

- Lets you write lyrics in section blocks. Each section has an option strip, and the tag shown under the section name is exactly what Suno receives.
- Produces copy-ready fields for Suno (Alt+1 to 8, or Next) and saves a song sheet plus a re-openable `.forge.json`.
- Three levels: Beginner, Intermediate and Advanced. A level only hides controls. Ctrl+K reaches everything.
- Uses your local Ollama model to draft, rewrite ("Rethink") and suggest alternatives. Parsing, rule checks and the vocal and space designers run offline in the page.
- Imports a `.txt` or `.docx` lyrics file (Replace, New song or Add to current).
- Analyzes a WAV, MP3 or FLAC in the page for key, tempo, time signature, chord loops and loudness, and suggests style ideas.
- Theme Studio with look presets, layout skins and embedded fonts. Settings for Ollama address, model, creativity, limits and libraries.

## Tech stack

- One HTML file (`suno-forge.html`) with inline JavaScript. No build step.
- Ollama for the local LLM. A PowerShell launcher (`launch.ps1`).
- Tests: Python (Playwright with Chrome), Node.

## Requirements

- Windows, with Chrome or Edge (folder saving and installed fonts need a Chromium browser).
- [Ollama](https://ollama.com) running locally with at least one model, for example `ollama pull qwen3:8b`. Models work best when sized for your GPU. Forge also works without a model, with the model features off.
- Optional: Node and ffmpeg for the audio accuracy script.

## Setup and install

Nothing to install. One-time step if setup says "This page is blocked by Ollama":

```
setx OLLAMA_ORIGINS "*"
```

Then quit Ollama from the system tray, start it again and press Check again in Forge.

## Usage

- Easiest: double-click `Launch Suno Forge.bat`. It starts Ollama if needed, loads a model, starts the audio helper if installed, and opens Forge in Chrome or Edge. The first run adds a desktop shortcut. Each run is logged to `logs\launch.log`.
- By hand: double-click `suno-forge.html`.
- Launcher options, in PowerShell: `.\launch.ps1 -WhatIf`, `.\launch.ps1 -Model qwen3:14b`, `.\launch.ps1 -NoBrowser`.
- Key shortcuts: Ctrl+K find any option, J/K next or previous section, R Rethink, Ctrl+, Settings, Ctrl+S Save, `?` lists all shortcuts.

## Configuration

- Ollama address, model, creativity, timeout, character limits and word libraries: Settings, General (Ctrl+,).
- Model instructions: Advanced, inspector, Lab.
- Save folder: Settings, Files.
- Environment variable: `OLLAMA_ORIGINS` (set on the Ollama side as above).
- No API keys. There is no log file in the page; use Settings, Files, Copy diagnostics or Download log.

## Tests

```
python3 _tests/verify.py                       # layout, levels and model flows (Playwright + Chrome)
python3 _tests/mkfix_lyrics.py                 # once
python3 _tests/verify_import.py                # lyric import
python3 _tests/mkfixtures.py _tests/audio      # once
python3 _tests/verify_audio.py                 # audio import and analysis
node _tests/accuracy.js "C:\path\to\songs"     # needs Node and ffmpeg
```

The tests use a stand-in Ollama (`_tests/olmock.py`) and generated fixtures.

## Project structure

```
suno-master/
  suno-forge.html   the app
  launch.ps1, Launch Suno Forge.bat
  _tests/           headless Chrome checks and mock Ollama
  _archive/         old mockups and earlier builds
  PLAN.md, DESIGN.md, SOURCES.md, CHANGELOG.md, KNOWN_ISSUES.md
```

`SOURCES.md` lists each Suno claim the app relies on with its source tier (audited 2026-11-14).

## Status and notes

Personal project. This repository is private.

- Version 0.8.0 (2026-11-24). Checks so far used generated fixtures, and `KNOWN_ISSUES.md` says it has not yet been run on real song files.
- The audio analysis panel is partial, and `.docx` import skips headers, footers, footnotes and comments.
- The "Forge Audio helper" mentioned by the launcher is not in this repo, so what it does is unclear.