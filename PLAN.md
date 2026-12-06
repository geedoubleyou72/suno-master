# PLAN — SUNO FORGE (single-page lyric → Suno v6 prompt builder)

_Status (2026-11-24): **0.8.0 shipped** (A14 M1 lyric import). Earlier: **0.5.0 shipped** (A7 layout + Console look). Next: M4 verify, a real Analyze on wut-da-shop. Open: A6 item 1 (blocked on the dictionary file), A8 (offered, not approved), **A10 approved; M1 mockup delivered 2026-11-17** (`suno-forge-a10-m1-mockup.html`), design approved 00:47 (checks readout, Console default, Beginner 125%). Next: M1 build in a fresh session._

## Goal
One self-contained HTML file. You paste raw lyrics → it parses, analyzes, and suggests changes → it outputs separate, editable, copy-ready blocks for each Suno v6 Custom Mode input, plus an experimental lab.

## Scope boundary
**In**
- Input pane: raw lyrics, optional title idea, genre/mood hints
- Analyzer: section detection, syllable/line density, repeated-hook detection, rhyme scheme, chorus strength, char counts vs. limits, collisions (parentheses sung as backing vox, negatives in Style, artist names)
- Suggestions panel: accept/reject per suggestion
- Output blocks (each editable + 1-click copy): **Title · Style of Music · Exclude Styles · Lyrics (with metatags) · Settings card** (model v6 / v6-wild / v6-mini, Weirdness, Style Influence, Audio Influence, vocal gender, instrumental, Variety off/on, Max Mode) · **v6 Edit Prompts** (section edit + lyric refinement phrasing)
- Experimental tab: community (Reddit) techniques, each labeled "unverified / test it"
- Fully configurable: editable tag libraries, style-formula order, limits, slider presets — saved locally, plus import/export JSON
- Copy All button

**Out**
- Talking to Suno directly (no API, no auto-submit)
- Audio upload or analysis
- Accounts, cloud sync

**Analysis engine:** local Ollama (`localhost:11434`). The page reads `/api/ps` and uses whichever model is loaded right now, with a dropdown to override. If Ollama is off, it falls back to rule-based analysis and shows that it did. The parsing, counting and checks against Suno's rules always run without the model. The model adds suggestions, style tags and edit prompts.
**Look:** Apple style. Light and dark mode follow Windows.
**Type:** _[blank: pick a / b / c]_
**Location:** `Desktop\SUNO MASTER\` → `suno-forge.html` + `PLAN.md`

## Milestones
1. Visual layout mockup: clickable, all panels, fake data. You review it.
2. Parser + analyzer + output generation wired
3. Config layer (libraries, presets, local storage, JSON import/export) + experimental tab
4. Verify: real lyrics run through, every copy button tested, evidence pasted

## Done criteria
- One .html file that opens offline by double-clicking on Windows
- Paste lyrics → all output blocks fill in under 1 second
- Every block editable, every copy button puts exactly that block on the clipboard
- Character counters warn before Suno's limits
- Config survives a reload; export → import gets the same state back
- Experimental items clearly separated and labeled

## Risks
- Opening the file by double-click makes Chrome send `Origin: null`, which Ollama may block. That can't be tested from here and gets verified in milestone 2. If Ollama blocks it, the page shows a one-line fix (`setx OLLAMA_ORIGINS "*"`, then restart Ollama).

## Open unknowns
- The v6 Style and Lyrics limits aren't officially documented (v4.5–v5.5 were ~1,000 / ~3,000 characters). The limits will be configurable, with those numbers as defaults.

## Amendments
### A1 · 2026-11-14 · Artist / style reference decoder (APPROVED 21:00)
**Ask:** You type an artist name and/or a style. The app analyzes it and works its key traits into the Style tags and the lyric section tags.
**Backend:** your local Ollama model does all the analysis. Forge never connects to Suno; it only produces text you copy.
**Name handling:** the artist name is sent to your local model so it can decode the traits. The name is stripped from the copy-ready text by default, because Suno ignores or rejects names pasted into it. A setting, "Keep artist names in output", turns that off.
**Proposed design**
- **Source dock:** a new "Sound references" field. Add one or more artists or styles as chips, each with a blend weight (e.g. 70/30).
- **Decoding:** your local Ollama model breaks each reference into a trait sheet with these rows: genre/era · tempo feel · vocal timbre and delivery · signature instruments · production texture · song structure habits · lyrical devices (imagery, POV, rhyme density).
- **Routing:** each trait row has a switch for where it goes: **Style** · **Lyric tags** · **Off**. Sound traits default to Style. Delivery and structure traits default to section tags (e.g. `[Verse 2: half-spoken, close-mic]`, `[Bridge: gang vocals]`). Lyrical devices default to Suggestions only.
- **Output:** traits merge into Style through the formula order and character limit. A guard strips any artist or band name that slips through.
- **Saving:** decoded references can be saved to a "Style DNA" library in Settings, so a reference is decoded once and reused offline.
- **Without Ollama:** decoding needs the model. If Ollama is offline, only DNA entries you already saved work.
**Out of scope:** reproducing any artist's actual lyrics or melodies. The decoder describes a sound; it never copies one.
**Milestone impact:** adds milestone 1b, a mockup of the decoder panel and its routing, before milestone 2.
**Status:** 1b mockup delivered 2026-11-14 · awaiting your review

### A2 · 2026-11-14 · Vocal Designer + source-audit corrections (APPROVED 21:23)
**Ask:** a dedicated section for creating a specific vocal style.
**Proposed design.** A new **Vocal** card sits between Style and Exclude, plus a vocal map for each section.
- **Identity, set in layers:** Gender (sets Suno's Vocal Gender control) → timbre (gritty, warm, airy…) → register/range → delivery (belted, breathy, half-spoken, falsetto, rap) → emotion → regional color → texture (doubled, harmonies, ad-libs). Each layer has chips from the Vocal library, plus ideas from the model.
- **Where each part goes:** the identity phrase goes into Style's vocal slot. Changes partway through the song become section tags, e.g. `[Chorus: belted, doubled]`. Unwanted voices go to Exclude (choir, female vocals…).
- **Section vocal map:** a table of every section × lead (A / B / both) × delivery cue × backing vocals. Backing-vocal lines can be wrapped in parentheses.
- **Duet mode:** adds "duet" to Style, caps how often the singer switches, and warns that duets work best generated section by section. Labeled community.
- **Suno Voice in use:** you mark it, and Forge trims vocal descriptors from Style, since they can clash with the Voice. Labeled community. It also reminds you that the Voices FAQ says to raise Audio Influence.
- **Artist references** (A1): an artist's vocal traits feed straight into the layers.
- **Fully configurable:** layer order, library entries, and on/off per layer.

**Corrections found in the source audit**, to be applied with A2:
- C1. Variety is a **slider** (0 = keep your tags), not an on/off switch.
- C2. Max Mode costs "more credits", exact amount unpublished. Remove "about 2×".
- C3. The "Persona / Voice" row becomes **Voice**, since Voices replaced the Personas button.
- C4. Add the **Duration** (Auto/Custom) and **My Taste** controls to the Generation card.
- C5. The 1,000 / 3,000 character limits are labeled "unofficial default", with a note that another source says ~200.
- C6. Lab labels match SOURCES.md tiers. "Variety off" moves out of Lab, since it's now official. "Instrumental break stretch" becomes "Open question". "Scream via tag" becomes "Secondhand".

**Milestone impact:** adds 1c (Vocal Designer mockup + C1–C6) before M2.

### A3 · 2026-11-14 · Spatial / stage placement + live sync (APPROVED 21:23)
**Ask:** spatial elements (left/right, front/back, center), and every switch updates the Style tags, lyric tags and other outputs live.
**Constraint (from research):**
- Suno outputs a **stereo** mix, and nothing official says prompts control panning. A mixing company reports that Suno output tends to sit in a narrow stereo field with little panning.
- Real left/right placement is officially available in **Suno Studio**: a pan slider per track, plus pan automation. Studio is Premier-only.
- True front/back (surround) placement doesn't exist in Suno. It would happen in a surround-capable editor such as DaVinci Resolve's Fairlight.
**Proposed design.** A new **Space** card with two halves:
1. **Prompt hints** (labeled community/unverified):
   - **Width:** narrow / wide stereo goes to Style.
   - **Depth:** close-mic / room / distant goes to Style, and per section to tags (e.g. `[Bridge: distant, cavernous reverb]`).
   - **Movement:** "stereo ping-pong delay", "panning effects" go to Style or tags.
2. **Stage map:** a drag-and-drop grid with left / center / right across and front / mid / back down. Place vocals and instruments on it. Forge writes a **Mix sheet**: pan %, level offset and reverb send per stem, with pan changes per section. You can copy it as text for Suno Studio, or as a Resolve Fairlight note. Front/back is shown as depth for stereo, and only becomes true surround placement in Resolve.

**Live sync (applies to every card):**
- Every switch, chip, slider and router (Vocal, Space, References, Lab, Generation) rebuilds the affected outputs instantly: Style, section tags, Exclude, Generation settings and the Mix sheet.
- Changed text flashes briefly and shows "what changed". Undo is Ctrl+Z.
- If something you typed by hand would be overwritten, that field gets a lock pin so your edit is kept.
**Milestone impact:** 1c grows to Vocal + Space + live sync + C1–C6 corrections.

### A4 · 2026-11-14 · Saved personas + documented song sheets (APPROVED 21:23)
**Ask:** save each persona, and all style and lyrics, as a well-documented output.
**Proposed design:**
- **Forge Personas.** A persona is a saved vocal design: the A2 layers, the section vocal map, duet settings, vocal traits from references, and an optional "uses my Suno Voice" note. They're called *Forge* Personas so they don't get confused with Suno's old Personas (now Voices).
  - Actions: save, rename, duplicate, load, and pick from the Vocal card.
  - Each persona has its own one-page spec.
- **Song Sheets.** One save holds the complete state of a song:
  - your raw lyrics and the formatted lyrics, title, Style, Exclude
  - Generation settings, the persona used, decoded references, the Space mix sheet
  - Lab toggles, which suggestions you kept or undid, the model used, date and version number
- **Formats (pick which in Settings):**
  1. **Styled HTML song sheet**, using your doc format: quick overview · key details (every copy-ready block) · what to look out for · risks · condensed reference chart. Prints to PDF cleanly.
  2. **Markdown** (.md) for notes.
  3. **JSON** to re-open the song in Forge exactly as it was.
- **Load = full restore.** Loading a persona or song file sets every control to match it:
  - vocal layers, section map and duet mode
  - references and how each trait is routed, plus Space stage positions
  - Generation sliders and switches, Lab toggles, and any hand-edited fields you pinned
  - Outputs rebuild live from those settings.
- **Editing a loaded file:** change anything at any time. The header then shows "● Modified", with **Save** (next version, v3 → v4), **Save as new**, and **Revert**.
- **Persona ↔ song link:** a song remembers which persona it used. If you update a persona, songs using it show "Persona updated · apply to this song?" and never change silently.
- **Library panel:** browse, search, open, duplicate and compare saved songs and personas. Saving again creates v2, v3 and so on, so the history is kept.
- **Where files go:** Chrome lets you pick a folder once (e.g. `Desktop\SUNO MASTER\Songs`) and every save lands there. Whether that works on a double-clicked page gets verified in M2. If it doesn't, Forge falls back to normal downloads.
**Milestone impact:** 1c adds a Library panel, the persona save flow and a sample exported song sheet.

### A5 · 2026-11-14 · Theme Studio + priority layout when narrow (APPROVED 21:23)
**Ask:** tie all interface options and colors together, with control over card styles, background images, color schemes, borders and fonts. When the window is narrow, the most important information comes first.
**Theme Studio** (a Settings tab with a live preview of the real interface):
- **Linked mode (default).** Pick 1–2 seed colors. Forge builds the whole palette from them: background, surface layers, text levels, accent, metatag color and borders. Switch any role to **Unlinked** to set it by hand.
- **Background:** solid, subtle two-tone, or **image** (pick a file; it's stored inside Forge, so it doesn't break if the original moves). Image controls:
  - dim (0–90%) and blur (0–40px)
  - fit (cover/contain/tile), position, and tint toward the accent color
- **Cards:**
  - style: Solid · Hairline · Raised · Outline · Translucent
  - corner radius, border width/color/opacity, shadow depth, padding density (compact/comfortable/spacious)
- **Fonts:**
  - separate pickers for display, UI and lyrics, starting with the bundled Fraunces + Inter
  - **any font installed on Windows**, via Chrome's local-fonts permission
  - size, lyric line height and letter spacing
- **Readability guard:**
  - every text/background pair is contrast-checked live
  - below 4.5:1 it shows a warning and a one-click "fix" that nudges the text color
  - a background image gets an automatic dim floor so text stays readable
- **Themes are files:** save, duplicate, export and import them, and they show up in the Library (A4). Graphite, Paper and Kammer are built in. Per-section and global reset.
- **My objection, for the record:** the design rules ban glass-style cards. "Translucent" stays available because it's your app, but it has a minimum opacity and isn't the default.

**Priority layout** (the order is configurable by dragging it in Settings):
| Window width | Layout |
|---|---|
| ≥ 1280px | 3 columns, as now |
| 1000–1279 | Inspector slides over the page instead of taking a column |
| 720–999 | Source becomes a pull-down drawer; single column |
| < 720 | Compact stack: each card collapses to its header + copy button, tap to expand |

- **Stacking order when narrow:** sticky action bar (Analyze · Copy all · copy buttons for each field) → Lyrics → Style → Exclude → Vocal summary → Generation → Title → Issues (count + top 3) → Edit prompts → Space / Mix sheet → References → Lab.
- The copy buttons stay pinned at the top, so you can copy any field without scrolling.
**Milestone impact:** 1c adds Theme Studio, the priority layout, and screenshots at 1440 / 1100 / 860 / 640 widths.

## Status — 2026-11-14 21:5x
- **M1c mockup delivered** (`suno-forge-mockup.html`): A2–A5 + C1–C6, verified in headless Chrome at 1440 / 1100 / 860 / 640 / 125% DPI, 0 script errors.
- **Next: M2**, real wiring. Ollama `/api/ps` + generate calls, the double-click (file://) Origin test, embedded fonts for offline use, folder save on your machine, and the library editors.
- **Open:** the Fraunces font hasn't been seen rendered yet (Google Fonts is blocked in the test container, and the Chrome extension wasn't connected).


## Status — 2026-11-15 · M2 delivered (0.2.0)
- `suno-forge.html` is wired: real rule engine, Ollama client (structured JSON), live analyze flow, Style DNA, editable libraries, persistent save folder, font embedding, diagnostics log.
- **Verified** against a stand-in Ollama in headless Chrome: analyze, reference decode, name scrubbing, suggestion undo, model-written edits, save + re-open, and each failure mode (blocked, unreachable, timeout, broken JSON, cancel) shows the right banner, with 0 page errors.
- **Pending (Grant):** double-click the file on wut-da-shop and confirm the splash finds his loaded model, or apply the `OLLAMA_ORIGINS` fix. See KNOWN_ISSUES.md.
- Next: M3, decided after real use. Candidates: a smarter syllable/rhyme dictionary, an Ollama streaming progress meter, a Suno-ready copy order per field.

- 2026-11-15 refinement (A1, no new scope): trait routing changed from one-of (Style / Tags / Off) to independent Style + Tags switches, at Grant's request. Re-check button bug fixed. → 0.2.1

## Status — 2026-11-15 · M3 delivered (0.3.0)
- What was left of the original M3 scope (config layer) is built: Generation presets, a Style formula editor (order, on/off, fit to limit), and a full backup/restore. The done criterion "export → import gets the same state back" is now verified.
- ~~Still unverified on wut-da-shop: a double-clicked page talking to your real Ollama.~~ **Confirmed by Grant, 2026-11-15 17:44.**
- **Next:** M4 verify, real lyrics on your machine. A6 below is waiting for your decision.

### A6 · 2026-11-15 · M3+ refinements (APPROVED 17:52 · items 2+3 shipped in 0.4.0 · item 1 blocked on dictionary file)
These are the "after real use" candidates from the M2 status. They're new scope, so they need your approval.
1. **Pronunciation-aware syllables + rhyme.** An embedded compact dictionary (~25k common words with a stress/vowel key, around 400–600 KB) replaces spelling guesses. Fixes "fire/prayer" counts and finds "died/side"-type rhymes. Cost: the file roughly doubles in size.
2. **Live Ollama progress.** Streams tokens, shows a token counter, elapsed time and the model name, and makes Cancel instant. The structured JSON is still validated at the end.
3. **Suno-ready copy order.** "Copy all" follows the order of Suno's Custom Mode screen. Adds a step-through copy mode: each press of Ctrl+Shift+C copies the next field and shows which one is next.

### A7 · 2026-11-15 · Layout re-engineer + fast navigation (APPROVED 18:32 · BUILT in 0.5.0)
**Ask:** the layout should rearrange and squeeze properly in any browser window. Make it look great and quick to navigate.
**Measured in 0.4.2** (headless Chrome, 12 widths from 420 to 1920 px):
- The top bar overflows at **every width up to 1440**. At 1280 the **Analyze button is pushed off-screen** (its right edge sits at 1358 px).
- The fixed side columns (340 + 371 px) squeeze the output column to **568 px at 1280**.
- In overlay mode (1180) the inspector tabs run off the edge. Below 720 px the copy rail runs off the edge.
- In short, the A5 breakpoints exist, but nothing below them yields space properly.
**Proposed design**
1. **Fluid shell:** a grid whose side docks shrink smoothly, with a guaranteed minimum width for the output column. The docks fold to icon rails *before* the output gets squeezed. Cards adapt to their own width, not just the window's.
2. **Priority top bar:** Analyze and Next-field copy are always visible. Song name, model, Library and Settings fold one by one into a "⋯" menu. Nothing overflows at any width from 360 to 2560.
3. **Fast navigation:**
   - **Ctrl+K command palette:** jump to any card, setting, song, persona or action.
   - **Section rail** that highlights the card you're looking at.
   - Cards collapse, and remember whether they were collapsed. **Focus mode** shows one card full-width.
   - On narrow windows the inspector becomes a bottom sheet.
4. **Visual pass** by the design-engineer before any build: spacing scale, panel motion (which respects reduced motion), and the copy rail.
**Process:** design-engineer mockup at 1920 / 1440 / 1280 / 1024 / 768 / 420 → your pick → build → verify.
**Done criteria:**
- 0 elements past the viewport edge at 12 widths from 360 to 2560 px
- Analyze always visible
- output column ≥ 560 px at ≥ 1024 px
- any action reachable in ≤ 3 keystrokes from Ctrl+K
- Existing test suites stay green.
- **2026-11-15 18:5x · 3 directions delivered:** `_archive/suno-forge-a7-directions.html` (Console · Libretto · Cabinet over the unchanged A7 shell). Spec in DESIGN.md.
- **2026-11-15 19:08 · LOOK DECIDED: Console** (Grant). Settled; not to be reopened.
- **2026-11-15 19:3x · A7 + Console BUILT as 0.5.0** (built in this session at Grant's request). Checks: 4 looks × 16 widths 0 overflow · 125% DPI 0 · 22/22 interactions · 0 page errors. Old build archived at `_archive/suno-forge-0.4.2.html`. **Pending (Grant):** a real Analyze on wut-da-shop.
- **A7 build brief (done in 0.5.0):**
  1. Port the A7 layout grammar into `suno-forge.html` (5-track shell, wide/mid/narrow/compact, top-bar priority fold, jump rail + scroll-spy, Ctrl+K palette, focus mode, icon strips, bottom sheets). Spec: DESIGN.md "A7 · Layout re-engineer".
  2. Make **Console** the default theme: tokens, radii 3/4/4, 13px body, 46px top bar, track-list card stack, CH-numbered Inter-caps card titles, ticked faders, segmented loading bar, empty-state limit meters. Spec: DESIGN.md "A7 · 3 directions", Console column. Reference CSS: the `html[data-dir=console]` block in `suno-forge-a7-directions.html`.
  3. Card-edge meter is **live**: `--fill` = current chars / Suno limit, only for fields with a known limit (Lyrics 3,000, Style 1,000). Other cards show an empty edge. Over-limit fills 100% and the edge turns `--danger`.
  4. Theme Studio: Console is the default preset with Tally orange as the default accent. The current Graphite ("A7 now"), Libretto and Cabinet ship as presets. The accent picker and per-role overrides keep working on top of every preset.
  5. Done = the A7 checks (16 widths, 125% DPI, Ctrl+K, focus mode, 4 states) re-run against the real app in Console with 0 failures, plus real Ollama Analyze on wut-da-shop.

**Note:** the "Fill Suno" bookmarklet that was floated as A7 is renumbered **A8** (offered, not approved).

### A9 · 2026-11-16 · Structure buttons: song form + rhyme scheme (2 QUESTIONS OPEN · AWAITING APPROVAL)
**Ask (Grant):** quick buttons for lyric structures ("ABBA", "CVC"…). Click one and see how the lyrics **and** the tags change, shaped by the style.

**Goal:** one click previews a song form or rhyme scheme applied to the current lyrics, with a diff of the lyrics and the tags. A second click (or Enter) applies it, and Ctrl+Z undoes it.

**Scope boundary**
- **In:**
  - A **Structure** strip on the Lyrics card with two button rows:
    - **Form** (section order) and **Rhyme** (per-stanza end-rhyme pattern).
    - Each button shows a fit score against your current lyrics, e.g. "ABAB · 3 of 4 stanzas already fit".
  - **Preview before apply:** a live diff of Lyrics and Style, the "Changed" highlights already in the app, and the edge meter updating.
  - **Style-aware tags:**
    - Section metatags take descriptors from the detected genre: rock `[Chorus: belted, doubled]`, hip-hop `[Hook]` and `[Verse: 16 bars]`, EDM `[Build]` and `[Drop]`.
    - The recommended forms for that genre are marked ★.
  - A "Your original" button that's always there and goes back to your original order and words.
  - Ctrl+K entries ("Form: V-C-V-C-B-C", "Rhyme: ABAB").
- **Out:**
  - talking to Suno
  - meter or stress rewriting (A6 item 1 covers that)
  - melody

**Amendment 2026-11-16 23:50 (Grant):** 10 templates; genre/style buttons that come prewired; and, at launch, an option to make the layout and fonts very large.

**10 structure templates** (form + default rhyme), Grant to confirm:
1. **Radio Pop:** V-PC-C-V-PC-C-B-C · ABAB
2. **Verse-Chorus Rock:** V-C-V-C-B-C-C · AABB
3. **Chorus First:** C-V-C-V-B-C · ABAB
4. **Story Ballad:** V-V-C-V-C-Outro · ABCB
5. **AABA Standard (32-bar):** A-A-B-A · AABA lines
6. **Strophic Folk / Hymn:** V-V-V-V (refrain line) · ABCB
7. **12-Bar Blues:** AAB verses ×3 · AAB
8. **Hip-Hop:** Intro-V16-Hook-V16-Hook-V16-Hook · AABB couplets
9. **EDM Drop:** Intro-V-Build-Drop-V-Build-Drop-Outro · ABAB
10. **Through-Composed / Free:** sections stay in your order, no rhyme forcing

Rhyme row on its own: AABB · ABAB · ABBA · ABCB · AAAA · AAxA · Free.

**Genre buttons, prewired.** One click sets the template, section-tag descriptors, Style tags and a Generation preset:
- (see decision 4 for the final 15)

Each one is editable and saves as your own preset, so it works like the Generation presets.

**Display size at launch.** The start screen (and Settings → General, Ctrl+K) offers **Normal · Large · Extra large · Huge** (100 / 125 / 150 / 200%).
- **Assumption:** "the explorer's size directive" means the browser's own zoom mechanism. Forge scales the whole page like Ctrl+plus, so the A7 layout reflows. At 200% on a 1920 screen that's the 960 px "narrow" layout.
- **Also:** Ctrl+= and Ctrl+− step the size, Ctrl+0 resets it, and the setting is remembered.
- This reverses easily if Grant meant Windows display scaling instead.

**Decision points:** answers below are owned by Grant. Placement, preview UI and fit scoring are owned by the design-engineer.
_Answered by Grant, 2026-11-16 23:53:_
1. **Rhyme rewrites: c (both).** Rule preview is instant: reorder lines and mark the lines that break the scheme, with rhyme-word hints. A **Rewrite with model** button sends the line endings to Ollama, and the diff shows before you apply.
2. **Missing sections: a.** Add an empty placeholder tag (e.g. `[Bridge]` plus a "write here" slot).
3. **Repeated sections: full.** Every repeat of a chorus or hook is written out in full.
4. **Genres: 12 + 4.**
   - Metal becomes **Heavy Metal**.
   - Added **Punk Rock**, **Electronica** (separate from EDM) and **Old Western Country** (separate from Country).
   - Final 15: Pop · Rock · Punk Rock · Heavy Metal · Heartland/Americana · Country · Old Western Country · Hip-Hop · R&B/Soul · EDM · Electronica · Indie/Alt · Folk · Blues · Gospel/Worship.
   - The 10 templates stand as listed.
5. **Display size:** browser-style zoom, as assumed above (no objection).

**Amendment 2026-11-16 23:54 (Grant): drag style elements onto the lyrics.** The model then thinks about how that element affects the words.
- **Drag sources:** each Style element (genre, era, mood, instrument, vocal, production chips), the direction chips, and reference traits.
- **Drop targets:**
  - a **section** (its header lights up): that section only
  - the **whole lyric block**: the whole song
- **On drop, instantly (rules):** the element joins that section's metatag as a descriptor, e.g. drag "slide guitar" onto Bridge → `[Bridge: slide guitar]`. A chip on the section shows it's attached, with × to remove.
- **Model:** Ollama rewrites that section with the element in mind (imagery, word choice, cadence, line length), keeping meaning and rhyme scheme. The diff shows before you apply, and Ctrl+Z undoes it.
- **Without a mouse:** select a chip, press Ctrl+K → "Attach to section…", then pick the section.
6. **Model on drop:** _(Grant)_
7. **Move or copy:** _(Grant)_

**Milestones:**
1. Rule engine: form mapping, line reordering, fit scores, genre tag map.
2. Preview/apply UI on the Lyrics card, the genre button row, the launch size picker, drag-to-section, plus Ctrl+K.
3. Model path: rewrite or fill-in through Ollama (depends on answer 1/2).
4. Verify.

**Done criteria:**
- every preset previews in under 100 ms (rule path)
- apply/undo round-trips exactly
- "Your original" restores byte-for-byte
- tags change with genre
- the 0.5.0 layout and interaction suites stay green
- 0 page errors



---
## A10 · 2026-11-16 · FORGE AS A WRITING CANVAS: three skill levels (APPROVED 2026-11-17 00:03)
**Vision (Grant):** a writing canvas for custom-crafting a song with everything the latest Suno model can do.
- **Beginner:** fun and easy, great results.
- **Intermediate:** for someone with musical talent who sings or plays.
- **Advanced:** for someone who knows AI, the Suno platform and music.

A9 (templates, genres, rhyme/form, drag-to-section, display size) is absorbed into this as building blocks.

### Goal
One canvas where a song goes from idea to Suno-ready fields. The level controls how much of the machinery is visible and how much the model does for you, never what's possible. Switching level never loses work.

### Non-goals
- Talking to Suno, or generating audio
- Accounts or cloud
- Replacing Ollama with a hosted model

### Constraints
- Single HTML file. Local Ollama is the only AI.
- Windows + Chromium.
- The 0.5.0 layout grammar and Console look stay.
- Suno claims follow SOURCES.md tiers.

### Levels (derived draft, to confirm)
| | Beginner | Intermediate | Advanced |
|---|---|---|---|
| **Start** | genre button → mood/topic → _(Q1)_ | your lyrics or a template | anything, blank canvas |
| **Shaping** | big one-click moves: catchier · sadder · shorter · add a bridge · make it rhyme | templates, rhyme/form, drag style elements onto sections, syllables per line, vocal range | everything in 0.5.0: Lab, Style formula, Generation sliders, Space, edit prompts, model instructions |
| **Visible** | Lyrics, Style, Title, Copy-to-Suno | plus Exclude, Vocal, Structure, Analysis | all cards, inspector, Theme Studio |
| **Model's role** | does most of the writing, you steer | collaborator: suggestions + rewrites on request | tool: you direct every call |

### Pillar: "Human sound" (Grant, 2026-11-17 00:00)
**Goal (Grant):** tune Suno in every direction to get away from the AI-music sound. It runs through every level.

The v6 complaints this targets (sources checked 2026-11-17, see SOURCES.md):
- muffled, flat mixes
- a "slickness"
- clichéd lyrics ("neon dreams", "quiet whispers")
- vocals that read the line instead of performing it

The plan in five steps:
1. **Lyric cliché filter:** an AI-phrase blocklist (neon / midnight / echoes…) plus purple-prose flags, editable. Model rewrites are told to avoid the list.
2. **Breathing room:** syllable and line-length targets per section, so the singer performs instead of reading.
3. **Concrete Style:** 3–5 named instruments instead of adjectives; flag production overload; mix-space warnings when too many elements compete.
4. **Exclude discipline:**
   - keep 2–3 high-priority excludes, each paired with a positive replacement in Style
   - flag contradictions between Style and Exclude
5. **Performance and room tags:**
   - live / room / imperfection descriptors per genre
   - vocal performance cues (breath, grit, crack)
   - v6 vs v6-wild guidance

**Output:** a **Human score** on the Style and Lyrics cards. Each item that lowers it comes with a one-click fix, and the reasoning is shown so you learn it.

**Not promised:** a prompt can't fix audio Suno already rendered. A "finish outside Suno" checklist (stems → DAW/Resolve) covers that.

### Interface principles (Grant, 2026-11-17 00:01)
**Ask:** the most options per section that make sense, with complex areas not buried in menus, possibly icons instead of text labels.

**Q1 and Q3 taken from this, flagged:**
- **Q1 = c:** the model drafts **and** helps line by line.
- **Q3 = all:** key · BPM · time signature · chords · instrument · vocal range.

**Rules:**
1. **Depth is at most 1.**
   - Every option for a section is one click from that section's card.
   - The card's option strip expands in place.
   - No nested menus and no modal wizards.
   - Ctrl+K reaches every option by name.
2. **Per-section option strip:** each lyric section (Verse, Chorus…) gets its own icon row:
   - Performance: vocal delivery, intensity, breath/grit
   - Arrangement: instruments in/out, energy
   - Structure: bars, repeat, rhyme
   - Human-sound fixes
   - Attached style elements
3. **Icons:** one library only (Lucide, weight-matched), with no emoji.
   - **Fork (design-engineer objection):** icon-only labels hurt beginners and people you share with. Abstract ideas (Exclude, Weirdness, rhyme scheme) have no unambiguous icon.
   - **Counter-proposal:** labels scale with level:
     - **Beginner:** icon + label
     - **Intermediate:** icon + short label
     - **Advanced:** icon only
   - **Hold Alt** to overlay every label and shortcut on screen (like Office key tips). Tooltips show the label, shortcut and a one-line "what it does to Suno".
   - ~~The mockup builds both.~~ **DECIDED by Grant, 2026-11-17 00:03:** icons where relevant, made "iconic" and easy to understand; words where needed.
   - **Rule:** a control gets icon-only only if it passes the stranger test (a first-time user names it correctly from the icon alone). Otherwise it's icon + word, or a word alone.
   - Abstract Suno controls keep their words: Exclude, Weirdness, Style Influence, rhyme scheme.
   - Hold Alt and tooltips stay as the safety net. Labels by level is dropped.

### Audience (Q2, answered)
**Mainly Grant, shared with others later.** So:
- guided first-run Ollama setup: detect it, help with install and OLLAMA_ORIGINS, recommend a model by RAM/VRAM
- plain-language README
- no personal data inside the shared file

### Approval (Grant, 2026-11-17 00:03: "yes")
Taken as approval of the full A10 plan with the recommended defaults:
- **Q4 drag:**
  - Dropping an element adds the tag instantly.
  - The model runs when you click **Rethink**, so several drops are batched into one run.
  - The element is **copied**: it stays in Style and is emphasized in that section.
- **Q5:** 5 milestones, each in a fresh session.
- Q1 = c and Q3 = all, as read earlier.

### A11 · 2026-11-17 · Night looks (Grant, 00:18)
**Ask:** "a late-night vibe on the style picker: 5 presets with a cool jazzy and techno vibe, not too hard on the eyes."
**Scope:** five color presets on the Console skin, shown on the launch screen (step 3), the top-bar Look popover (L) and Theme Studio:
- Blue Note
- Smoke Room
- Last Set
- Warehouse
- Afterglow

**Rules:**
- text-1 around 12:1, with every pair at AA or better
- desaturated accents
- no gradients or glow

**Impact:** design only. It lands in the M1 build with no new milestone.
**Status:** included in the M1 mockup at Grant's direct request. Confirm when you pick M1.

### A10 · M1 design status (2026-11-17)
**Mockup:** `suno-forge-a10-m1-mockup.html`, with its handoff in DESIGN.md under "A10 · M1".
**Layout fix from Grant's 00:14 note:** the left panel competed with the center.
- The lyrics now live only in the canvas.
- Source becomes a quiet **Palette** of things to apply.

**Verified:** headless Chrome, 78/78 checks, 0 page errors.
**Awaiting Grant:**
- Human readout: Score or Checks
- default look
- Beginner display size

Then M1 is built into suno-forge.html.

### M1 design picks (Grant, 2026-11-17 00:47) · DESIGN APPROVED
- Human readout = **checks passed** (4 of 8)
- Default look = **Console**; Blue Note, Smoke Room, Last Set, Warehouse and Afterglow are presets (A11 confirmed)
- **Beginner starts at 125%** display size (a manual size wins)

**Next (fresh session, "A10 M1 build go"):** build M1 into suno-forge.html, following `suno-forge-a10-m1-mockup.html` and the DESIGN.md "A10 · M1" section. That covers the canvas with section blocks and option strips, the Palette, the level switch, the launch screen with Ollama setup, the night looks, and display size. Verify with the 0.5.0 suites plus `verify.py`. The Human-sound engine stays in M2; M1 ships the readout plus the 4+4 checks shown in the mockup.

### Next session: M1 brief
1. **Design-engineer mockup first** (no app code until Grant picks).
   - **Screens:** launch screen (level · display size · first-run Ollama setup), the canvas at all three levels, and a lyric section with its option strip open.
   - **Elements:** the Human score, drag-to-section, and the template + genre button rows.
   - **Fixed choices (settled):** Console look, Fraunces + Inter, Lucide icons by the stranger test.
2. Grant picks or adjusts.
3. Build M1 into suno-forge.html (canvas, level switch, launch screen, Ollama setup) and verify it with the 0.5.0 suites plus new checks.

### Status — 2026-11-17 · A10 M1 delivered (0.6.0)
Built into `suno-forge.html` following the approved mockup and the DESIGN.md "A10 · M1" section. That covers the canvas with section blocks and option strips, the Palette, the level switch, the setup screen with Ollama setup, the 5 night looks (A11), display size, the Human readout with 4+4 checks, and drag-to-section with Rethink.

**Verified:** headless Chrome with a stand-in Ollama, **85/85 checks, 0 page errors** (`_tests/verify.py` 70, `_tests/reg.py` 15). The 0.5.0 build is in `_archive/`.

**Forks taken (reversible), for Grant to confirm:**
1. **Analyze kept.** The mockup's top bar had no Analyze, but it's the only way pasted lyrics get model Style, Exclude, titles and edits. It stays in the top bar at Intermediate+ (it folds into ⋯ when the bar is crowded), and the Style card has **Suggest** at every level.
2. **Ideas and Refs tabs kept** next to Human · Analysis · Lab. The mockup showed three tabs, but the 0.5.0 suggestion and reference-routing UIs are real features. Ideas shows at Intermediate+, Refs at Advanced.
3. **The readout is x/4 per card and "x of 8" overall.** The mockup's "of 8" per card padded each card with 4 always-passing items. 0.6.0 counts only real checks.
4. **Draft sections are editable once the draft finishes**, not as each one lands. Esc keeps the sections already written.

**Not verified:** your real Ollama models (lyric quality, JSON reliability). That's the open "bake-off" unknown below and the first thing to test on wut-da-shop.
**Next:** M2 · Human-sound engine, in a fresh session.

### Decision points (owner)
- **Q1–Q5:** Grant (answered)
- How levels are shown, the launch screen, and the progressive-disclosure UI: design-engineer
- Rewrite prompts and quality gates: Claude

### Open unknowns
- How well local models write full lyrics from a topic (beginner quality). This needs a bake-off on Grant's installed models.

### Risks
- **Human sound is probabilistic.** It improves the odds, not a guarantee. Credits get spent testing. Mitigation: an A/B log of what worked per genre, kept in the Library.
- **"Great results" for beginners depends on model size.** A small model writes generic lyrics. Mitigation: quality gates (rhyme, syllables, cliché filter) plus regenerate.
- **Setup is the beginner's first wall:** Ollama install plus OLLAMA_ORIGINS. It depends on Q2.
- **Scope:** this is a multi-milestone build, not an amendment.

### Milestones (draft)
1. Canvas + level switch + launch screen (level and size) + first-run Ollama setup · **done, 0.6.0 (2026-11-17)**
2. Human-sound engine (cliché filter, breathing room, concrete Style, Exclude discipline, Human score)
3. Beginner flow
4. Intermediate tools (A9)
5. Advanced pass + verify

### Done-criteria
_(after answers)_

### Kill criteria
_(after answers)_

## A12 · 2026-11-17 · Audio import: analyze and split a WAV/MP3 (APPROVED 10:05 · ARCHITECTURE CHECKPOINT)
**Ask (Grant, 01:54):** "create an import for an actual wav or mp3 and have an engine break it apart." Then, at 01:56: "lets wire the best option."
**Read as:** the full engine (analysis, then stems, then lyrics), built in stages.

### Goal
Drop a WAV, MP3 or FLAC onto Forge and get three things, all on wut-da-shop with nothing uploaded:
1. Its key, BPM, chords and mood/genre tags, which fill Song facts and offer Style chips.
2. The track split into stems, saved as files.
3. The sung lyrics turned into section blocks on the canvas.

### Non-goals
- Generating or uploading audio, or talking to Suno
- Mixing, mastering or pitch-correcting the stems
- A DAW inside Forge
- Cloud separation services

### Constraints
- Forge stays one HTML file and keeps working without the helper. Analysis runs in the page. When the helper isn't running, its features show a "helper not running" state, the same way Ollama offline works today.
- Local only, on Windows with Chromium.
- The helper uses the GPU. Its memory is about 16 GB, inferred from the 0.4.2 measurement and not confirmed.
- The helper's stack and models are decided at the architecture checkpoint, not here.

### Decision points (owner)
- Stem set: **Grant** (Q1)
- Embed Essentia in the file or load it from the web: **Grant** (Q2)
- How the helper starts: **Grant** (Q3)
- Lyrics transcription in or out: **Grant** (Q4)
- Helper stack, separation model (BS-RoFormer or htdemucs) and transcription model: **Claude** proposes at the architecture checkpoint, Grant approves
- Where the import sits in the UI (palette, empty states, drop anywhere): **design-engineer**

### Open unknowns
- How fast separation runs on Grant's card, per 3-minute song.
- How accurate transcription is on sung vocals. Sung lyrics are known to be harder than speech.
- How accurate Essentia's key, BPM and chords are on Grant's genres. This needs a 10-song test from `Desktop\SUNO SONGS`.

### Risks
- **Tempo can come out at half or double the real BPM, and key can be wrong on modal music.** Mitigation: show the alternatives with a confidence value. Nothing is applied until you press Apply.
- **Stems carry artifacts and bleed.** Mitigation: pick the model by testing on Grant's own songs.
- **The helper is a big install** (PyTorch, CUDA and models, several GB). Mitigation: a one-click installer with a check-everything step, in the same pattern as HARNESS.
- **Transcription can invent lines.** Mitigation: mark low-confidence words and keep timestamps so a line can be checked.
- **Licensing when sharing.** Essentia.js is AGPL-3.0, so a shared Forge that bundles it ships under AGPL terms. Since the single HTML file is its own source, that's mostly a notice in the README.
- **Copyright.** Analyzing commercial reference tracks locally is fine for study. Forge never redistributes stems.

### Milestones
1. **In-page analysis** (Essentia.js): an import drop zone; key and scale, BPM (with the half/double choices), chords per bar, mood and style tags. Results go to Song facts and to Style chips as suggestions you apply.
2. **Forge Audio helper:** a local service that splits a track into stems, saved under `Songs\<song>\stems\`, with live progress and Cancel. Its status appears on the setup screen and the status bar next to Ollama.
3. **Lyrics from vocals:** transcribe the vocal stem, split it into sections using pauses and repeats, and fill section blocks with uncertain words marked.
4. **Verify and docs:** extend `_tests`, add helper-down and bad-file states, and update the README.

### Done-criteria
- Dropping a 3-minute WAV fills facts and Style suggestions in the page, with no helper.
- With the helper running, the chosen stems land on disk and are listed in Forge (play, open folder, copy path).
- Transcribed lyrics become section blocks.
- Every helper-down and bad-file state has a clear message.
- The verify suite is extended and shows 0 page errors.

### Kill criteria
- If separation takes more than 5 minutes per song on Grant's card, or the helper install fails twice, ship milestone 1 only.
- If key or BPM is wrong on more than half of Grant's 10 test songs, stop auto-filling and only show the results.

### Approval (Grant, 2026-11-17 10:05: "approved")
- The four questions weren't answered, so A12 is approved with these defaults. Each can still be changed before the milestone that uses it:
  - **Q1 Stems:** 4 (vocals · drums · bass · other). 6 stems is a later option. Needed at M2.
  - **Q2 Engine:** embed it in the HTML, so it works offline. Needed at M1.
  - **Q3 Helper start:** double-click "Start Forge Audio", with the tray as a later option. Needed at M2.
  - **Q4 Lyrics:** in, as milestone 3. Needed at M3.

### Architecture (proposed 10:05 · stack awaiting Grant's pick)
**Split:** the page does the light DSP and the helper does anything with a neural model.
- **Page, M1:**
  - **Engine and models:** Essentia.js. Its WASM is embedded as base64 and runs in an inline Web Worker, so the UI never blocks. It handles RhythmExtractor2013 (BPM, beats, half/double choices), KeyExtractor (key, scale, strength), ChordsDetectionBeats (chords collapsed into a progression) and Danceability/Loudness.
  - **Decoding:** Chromium's decodeAudioData reads WAV, MP3, FLAC and OGG.
  - **What you see:** results land as suggestions you apply to Song facts and the Style chips.
  - **Mood and genre tags move to the helper.** The in-browser classifiers need TensorFlow.js plus models of about 20 MB each, which would bloat the single file.
- **Helper, M2–M3:** "Forge Audio" on `localhost:11435` (Ollama is 11434).
  - **Endpoints:** `/health`, `POST /jobs` (file), `GET /jobs/{id}` (live progress), `/jobs/{id}/cancel`, `/stems/...`
  - **Access:** CORS is open to the page, as with Ollama.
  - **Output:** stems go to `Songs\<song>\stems\`, and lyrics to `<song>.lyrics.json` with timestamps.

**Stack options for the helper (decision point · Grant):**
| | A · Python service (recommended) | B · Python, older models | C · Native ONNX exe |
|---|---|---|---|
| Separation | audio-separator (BS/Mel-RoFormer, htdemucs) | demucs only | ONNX exports (fewer models) |
| Lyrics | faster-whisper large-v3-turbo | openai-whisper | whisper.cpp / ONNX |
| Mood and genre tags | CLAP or Discogs-style tagger | none | none |
| Install | uv venv + PyTorch CUDA, ~5–8 GB | ~4–6 GB | ~1–2 GB, single exe |
| Build effort | low | lowest | high |
| Quality | best | lower | middle |

### File map
```
SUNO MASTER\
  suno-forge.html            + Audio import, Essentia worker (embedded), helper client
  forge-audio\
    install.ps1              uv venv, torch+CUDA, packages, model download, self-test
    Start Forge Audio.bat
    server.py                FastAPI app: health, jobs, progress, cancel
    separate.py              stems
    transcribe.py            lyrics + timestamps
    sections.py              lyrics → sections (pauses, repeated lines)
    config.json              port, models, output root
    README.md
    logs\
  Songs\<song>\stems\      output
  _tests\                    + audio fixtures, a stand-in helper, page checks
```

### A12 fork · 2026-11-17 11:3x · engine for M1 (Claude, reversible)
- Essentia.js couldn't be fetched. npm, jsDelivr, unpkg and GitHub are blocked from both the cloud workspace and wut-da-shop's shell (HTTP 403 by policy).
- **Took the reversible path:** M1 ships Forge DSP 1.0, a pure-JS engine embedded in the HTML that runs in a Web Worker. It produces the same outputs the architecture listed for Essentia (key/scale/strength, BPM + half/double, beats, chords per beat collapsed into loops, loudness, a danceability proxy) behind one `forgeAnalyze()` call, so Essentia can replace it later without UI changes.
- **Side effect:** no AGPL code is bundled, so the README needs no licence notice. That resolves that risk.
- To flag at the checkpoint: swap to Essentia only if the 10-song real test misses (kill rule unchanged).

### Status — 2026-11-17 · A12 M1 delivered (0.7.0)
- **Built:** drop anywhere, a palette Audio group, a strip button and a Ctrl+K command. Results show as Apply rows for Key, Tempo, Time and Chords, plus measured Style ideas, Apply all, persistence in the song file and song sheet, and error states for type, decode, size, too short, too long and silent. Stop and Esc cancel.
- **UI placement** (the design-engineer decision point, decided by Claude inside the existing system): the top of the palette, because that's where you bring material in. Drop-anywhere covers Beginner, where the palette is folded. Flag it at the checkpoint.
- **Verified:** `_tests/verify_audio.py` passed 68/68 with 0 page errors, and `_tests/verify.py` passed 70/70 (no regressions). Engine: 9/9 synthetic fixtures right on key, tempo, time and loops, and a 3-minute WAV ran in 4.0 s in headless Chrome.
- **Open:**
  - The 10-song real-audio accuracy test. `Desktop\SUNO SONGS` has no audio files yet.
  - Grant's helper stack pick (A/B/C) for M2.
  - A real double-click test on wut-da-shop.

### Decisions (Grant, 2026-11-17 16:51)
1. **10-song accuracy test: ok.** Grant drops 10 Suno MP3s into `Desktop\SUNO SONGS`, then Claude runs `_tests\accuracy.js` (kill rule unchanged). Not run yet because the folder holds no audio.
2. **Helper stack: A, a Python service.**
   - Separation: audio-separator (BS/Mel-RoFormer, htdemucs)
   - Lyrics: faster-whisper large-v3-turbo
   - Tags: CLAP or a Discogs-style tagger
   - Install: uv venv with PyTorch CUDA
   - Architecture approved.
3. **UI placement approved:** Audio at the top of the palette, plus drop-anywhere and the strip button.

### Next session: M2 brief (Forge Audio helper)
- **Build `forge-audio\` per the file map:**
  - `install.ps1`: uv, torch+CUDA, packages, model download, self-test
  - `Start Forge Audio.bat`
  - `server.py`: FastAPI on 11435 with `/health`, `/jobs`, progress and cancel
  - `separate.py`: 4 stems
  - `config.json`, `README.md`, `logs\`
- **Forge side:**
  - Helper status on the setup screen and status bar, next to Ollama
  - "Split into stems" in the Audio panel, with live progress and Cancel
  - A stems list with play, open folder and copy path
  - A "helper not running" state
- **Verification limit:** Claude can't run PowerShell, CUDA or pip from here. The page side gets tested against a stand-in helper. The install and the separation speed (kill rule: over 5 min per song) need Grant to run `install.ps1` and one song on wut-da-shop and paste the output.

## A13 · 2026-11-17 16:52 · One-click launcher (ANSWERED 16:56 · BUILT, AWAITING GRANT'S RUN)
**Ask (Grant, 16:52):** "make them an easy script to launch everything"

### Goal
One double-click starts everything Forge needs, in order, and opens Forge. That means Ollama (allowing this page), the Forge Audio helper once M2 exists, and Forge itself in Chrome or Edge.

### Scope boundary
- **In:**
  - `Launch Suno Forge.bat` (double-click), backed by `launch.ps1`
  - **Ollama:** checks it's installed, then whether it's running. If it isn't, starts it with `OLLAMA_ORIGINS=*` for this run. Then confirms that `/api/version` answers and that a null origin is allowed.
  - **Forge Audio:** starts it if `forge-audio\` is installed, and skips it quietly if not
  - **Browser:** opens `suno-forge.html` in Chrome, falling back to Edge
  - **Console:** one line per step (OK / START / SKIP / FAIL) with a plain fix, and the window stays open on failure
  - **Extras:** a desktop shortcut "Suno Forge", a log in `logs\launch.log`, and an optional model warm-up (Q1)
- **Out:** a tray app, auto-start with Windows, closing anything on exit, and installing Ollama or the helper. The launcher only starts what's already installed.

### Milestones
1. `launch.ps1` + `.bat` + shortcut creator, tested on Claude's side by a dry-run mode (`-WhatIf`) on the logic
2. Grant runs it on wut-da-shop three ways (Ollama stopped / running / running-but-blocking) and pastes the console output
3. README "Run" section updated

### Done-criteria
- A cold start (nothing running) → Forge opens with the model connected in under 30 s
- Ollama already running → it isn't restarted (unless Q2 says otherwise when it blocks Forge)
- Ollama missing → a clear message plus the download link, and the window stays open
- The desktop shortcut works
- Grant's pasted output for all three runs shows no FAIL

### Answers (Grant)
- **Q1 Preload a model at launch:** `qwen3.5:9b` (changed from 4b at 17:11 because 4b isn't installed), kept in VRAM for 30 minutes after its last use. If it isn't installed, the launcher warns and shows the pull command.
- **Q2 Ollama is running but blocking Forge:** yes, restart it automatically with `OLLAMA_ORIGINS=*` for that run.
- **Built 16:5x:** `Launch Suno Forge.bat` + `launch.ps1`.
  - Switches: `-WhatIf` dry run, `-NoBrowser`, `-Model <name>`.
  - Every step is logged to `logs\launch.log`.
  - Not run yet: there's no PowerShell in Claude's environment. Milestone 2 (Grant's three runs) is open.

## A14 · 2026-11-24 · Lyric file import: .txt / .docx (APPROVED · M1 GO 18:51)
**Ask (Grant):** upload a .txt of lyrics into an editing area so it can later be broken into song format.
**His answers:** don't split anything · analyze the file first · then a Notepad-style area to move text around · keep existing tags · ask each time where it goes · add .docx · each additional import gets its own colored section.

### Goal
Bring lyric files into Forge, show an analysis first, then let Grant rearrange the text freely in a Notepad-style area.

### Scope boundary
- **In:** .txt and .docx import · a read-only analysis · a free-text editing area · a colored block per import · existing tags kept
- **Out:** automatic splitting or relabeling · changes to style tags

### Flow
1. Import button or drop the file anywhere on Forge.
2. Forge asks every time: **Replace** · **New song** · **Add to current**.
3. Analysis panel first: instant counts (lines, stanzas, words, tags found, repeated blocks, syllables per line), then the existing Ollama analysis.
4. Text lands in the editing area unchanged: tags kept, no splitting. Cut, paste and move lines like Notepad.
5. Each import after the first gets its own tint, and the tint stays with its lines when they move.

### Architecture (Grant, 1A 2A)
- **1A · .docx read in the browser:** Forge unzips the .docx itself (built-in `DecompressionStream`) and reads `word/document.xml` paragraphs. No library, offline, no helper needed.
- **2A · plain textarea with colors painted behind it:** real Notepad behavior (cursor, native undo, typing). Every line remembers its import; cut/copy/paste inside Forge keep the tag; Alt+↑/↓ and a margin handle move lines. No library.
- **Colors:** 6 tints that suit Console, fixed order. Import #1 has no tint; tints start at #2.
- **Saving:** the sheet (text + per-line import tags + import list) lives in the song state, so it saves to `.forge.json` and restores on open.
- Limit with 2A: text pasted from outside Forge takes the tint of the block it lands in.

### File map
```
suno-forge.html
  CSS   /* A14 lyric sheet */       .lsheet panel · .ldlg dialog · drop overlay text
  HTML  #lsheetWrap                 above #canvasInner, inside #canvas (own render, so typing never loses the caret)
        #palLyr + #lyrFile          palette "Lyrics" group, above Audio
        #lyrStrip                   strip button above the audio one
        <dialog id="lyrDlg">        where-should-it-go / error dialog
  JS    /* A14 · lyric import */    decodeTxt · unzipEntry · docxText · lyrRead · lyrQueue · lyrDialog
                                    sheetApply · sheetRealign · renderSheet · wireSheet · routeDrop
        emptyState / normS          S.sheet = {text, src[], imports[], open}
        wireAudio drop handler      routes .txt/.docx → lyrics, audio → audio, .doc/.rtf/.pdf/.odt/.md → clear message
        kpItems · emptyHTML         Ctrl+K "Import lyrics file" · import buttons on every level's empty state
_tests/mkfix_lyrics.py              .txt in UTF-8 / BOM / UTF-16 LE+BE / Windows-1252 · .docx from python-docx and LibreOffice (tags, tables, line breaks, tabs, text box) · bad files
_tests/verify_import.py             headless Chrome checks
```

### Milestones
1. Import for .txt and .docx, plus the Replace / New / Add prompt
2. Analysis panel
3. Editing area with colored blocks that stay with their lines when moved
4. Test on 5 of Grant's real files (mix of .txt and .docx, at least one with tags)

### Done-criteria
- Real files import without losing any text or tags
- The analysis shows before editing
- Colored blocks stay right after cut and paste
- Proof is from an actual run

### Risks
- After heavy cut/paste a moved line could take the wrong color (covered in M3 tests)
- .docx tables and text boxes come in as plain lines

### Kill criteria
If colors can't stay reliably attached to their lines, drop back to a color stripe in the margin per import.

### A14 fork · 2026-11-24 · M1 placement (Claude, reversible · flag at checkpoint)
- **Where the text lives:** a new **Lyric sheet** panel above the song, separate from the section canvas. This keeps "don't split anything" literal: the canvas only holds split sections, so the sheet holds the raw text.
- **What the three choices act on:** Replace = the sheet; New song = a fresh song + the sheet; Add = append to the sheet. The song canvas is never touched by Replace or Add.
- **Not built:** a button that sends the sheet into the song (split by its tags). Grant's first ask said "eventually broken down into the song format", so this needs his call.
- **Several files at once:** asked one by one, in order.

### Status — 2026-11-24 · A14 M1 delivered (0.8.0)
- **Built:** .txt (UTF-8, UTF-8 BOM, UTF-16 LE/BE with or without BOM, Windows-1252) and .docx (in-page unzip, paragraphs, breaks, tabs, tables, text boxes once, tracked deletions skipped) · Replace / New song / Add dialog with quick counts and a 10-line preview · R/N/A/Esc keys that don't leak to Forge shortcuts · Lyric sheet with per-line import tags (LCS realign on edit), fold/copy/clear, saved with the song · drop routing + overlay text · palette, strip, Ctrl+K and empty-state entry points · error messages for 9 bad-file cases.
- **Verified (headless Chrome):** `_tests/verify_import.py` 91/91, 0 page errors. Regressions: `verify.py` 70/70, `reg.py` 15/15, `verify_audio.py` 68/68.
- **Open:** M2 analysis panel · M3 painted tints + line moves · M4 Grant's 5 real files · the "send to song" decision above · a real double-click run on wut-da-shop.
