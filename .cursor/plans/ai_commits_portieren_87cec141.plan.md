---
name: AI Commits Portieren
overview: Step-by-step Port aller 46 Commits nach `8eb3b42` aus dem AI-Repo in das Non-AI-Projekt — chronologisch, ohne LLM/STT/Chat — ausgehend vom bereits vorhandenen WIP (SFX-Toggle, tk_toplevels, Ads/Glitch-Fixes).
todos:
  - id: phase-0-wip
    content: "Phase 0: WIP (fffb39c/4eba0f4/d91d564) abgleichen, testen, committen"
    status: completed
  - id: phase-1-tweaks
    content: "Phase 1: Micro-Tweaks (mood/nudge/poem/quotes)"
    status: completed
  - id: phase-2-wiggle
    content: "Phase 2: Drag/Wiggle Sprites + Movement"
    status: completed
  - id: phase-3-dialog
    content: "Phase 3: Daily neutral + Back-Buttons (ohne Chat)"
    status: completed
  - id: phase-4-ux
    content: "Phase 4: Fancy-Timeout, Fullscreen-Minimize, Bubble-Flip"
    status: completed
  - id: phase-5-seasonal
    content: "Phase 5: Seasonal Modifiers, Robustheit ADAPT, Fact-Variety"
    status: completed
  - id: phase-6-music
    content: "Phase 6: Music Seeking → Mute → Labels → Comments"
    status: completed
  - id: phase-7-games
    content: "Phase 7: Memory-Difficulty, defer speech, Hangman-Dim"
    status: completed
  - id: phase-8-sprites
    content: "Phase 8: Dizzy/Blush/Renames/Sleep/Asset-Tweaks"
    status: completed
  - id: phase-9-launcher
    content: "Phase 9: Docs, BAT-Launcher, Icons"
    status: completed
  - id: phase-10-dpi
    content: "Phase 10: dpi.py + Multi-Monitor Stabilisierung"
    status: completed
  - id: phase-11-sfx
    content: "Phase 11: SFX-Volume + sfx_channels Per-Kanal-UI"
    status: completed
isProject: false
---

# Port-Plan: AI-Commits → Non-AI Desktop Assistant

## Ausgangslage

| | |
|---|---|
| **Quelle** | [Alina2140/KinitoPet-Desktop-Assistant-AI](https://github.com/Alina2140/KinitoPet-Desktop-Assistant-AI) — lokal: [`ai-info/KinitoPet-Desktop-Assistant-AI`](ai-info/KinitoPet-Desktop-Assistant-AI) @ `9eda65c` |
| **Basis** | `8eb3b424` (*fix: remove old Video folder, fix huggingface…*) — **danach** alle weiteren Commits |
| **Ziel** | [`c:\Projekte\Privat\KinitoPET-Desktop-Assistant`](c:\Projekte\Privat\KinitoPET-Desktop-Assistant) (ohne Ollama/Whisper/Chat) |
| **WIP schon da** | Uncommittet: `fffb39c` + `4eba0f4` + `d91d564` (SFX-On/Off, `tk_toplevels`, Ads/Glitch/Nudges/Paint/WindowGrab) |

```mermaid
flowchart LR
  base["8eb3b42 Basis"] --> wip["Phase 0: WIP absichern"]
  wip --> p1["Phasen 1-5: Tweaks Movement UX"]
  p1 --> p2["Phasen 6-8: Music Games Sprites"]
  p2 --> p3["Phasen 9-11: Launcher DPI SFX"]
  skip["SKIP: LLM STT Chat"] -.->|nicht portieren| p1
```

## Harte Ausschlussregeln (bei jedem Commit)

**Nie übernehmen:** `kinito/llm/`, `kinito/stt/`, [`kinito/features/llm.py`](ai-info/KinitoPet-Desktop-Assistant-AI/kinito/features/llm.py), [`kinito/speech_chat.py`](ai-info/KinitoPet-Desktop-Assistant-AI/kinito/speech_chat.py), [`content/llm_prompts.py`](ai-info/KinitoPet-Desktop-Assistant-AI/content/llm_prompts.py), `memory/extractor.py`, `memory/question_planner.py`, [`features/emoji_picker.py`](ai-info/KinitoPet-Desktop-Assistant-AI/kinito/features/emoji_picker.py), Whisper/HF-Deps, Vision-Zweig in Screen-Comments.

**Bei ADAPT:** Diff aus AI-Repo lesen, nur Non-AI-Hunks übernehmen; AI-Hooks (`skip_ai`, `ai_hint`, Chat-Teardown) weglassen oder durch no-ops ersetzen.

**Arbeitsweise pro Commit:**  
`git show <hash> -- <files>` im AI-Repo → gezielt ins Ziel portieren → passende Tests aus AI mitnehmen (ohne `test_llm_*` / `test_voice_*` / `test_speech_chat`) → `pytest` für betroffene Tests.

---

## SKIP (5 Commits — nicht portieren)

| Hash | Grund |
|------|--------|
| `c2a0983` | Chat-Invite von Kinito |
| `e1deeab` | nur LLM-Prompts |
| `5797b47` | Chat-Fenster-Fokus / Chat-Font |
| `534a7fa` | Chat-Extractor / Fact-Spam |
| `7fc19f9` | Chat-Emoji-Dropdown |

---

## Phase 0 — WIP absichern (bereits im Working Tree)

Commits: `fffb39c`, `4eba0f4`, `d91d564` (+ Kenntnis: `694ecc3` Memory-`PermissionError` ist im Ziel schon drin)

1. Diff gegen AI-Tip für [`kinito/tk_toplevels.py`](kinito/tk_toplevels.py), Ads/Glitch/Nudges/Paint/Programs/WindowGrab, Dialog/SFX-Toggle abgleichen.
2. Tests: `tests/test_tk_toplevels.py`, `test_popup_image.py`, `test_settings_store.py`, `test_dialog_handlers.py`.
3. Als eigenen Commit abschließen, bevor neue Ports starten.

---

## Phase 1 — Micro-Tweaks

| Hash | Aktion | Dateien |
|------|--------|---------|
| `0002958` | FULL | [`content/mood_lines.py`](content/mood_lines.py) (`Mm.` → `Mmm.`) |
| `304e4df` | FULL | [`kinito/features/nudges.py`](kinito/features/nudges.py) (Chance 1/270 → 1/470) |
| `ad3ed5f` | FULL | [`kinito/speech.py`](kinito/speech.py) (`POEM_READ_MS` kürzer) |
| `bf717e4` | FULL | [`content/quotes.json`](content/quotes.json) (Rowling entfernen/ersetzen) |

---

## Phase 2 — Drag / Wiggle

| Hash | Aktion |
|------|--------|
| `ab5a718` | FULL: Sprites `GameAssets/sprites/Drag/`, [`content/hold_lines.py`](content/hold_lines.py), Wiring in [`kinito/assets.py`](kinito/assets.py), [`kinito/app.py`](kinito/app.py), [`kinito/movement.py`](kinito/movement.py) |
| `b2b0419` | FULL: Wiggle-Feintuning in `movement.py` |

Tests aus AI: `test_movement.py` (Drag-Wiggle), `test_hold_lines.py`, `test_assets.py`.

---

## Phase 3 — Dialog-UX ohne Chat

| Hash | Aktion |
|------|--------|
| `3acedad` | **ADAPT:** Neutral-Button + Daily-Question-Keys in [`content/dialog_registry.py`](content/dialog_registry.py) / [`dialogue.py`](content/dialogue.py) / Memory-Keys+Store; **kein** `llm_prompts` |
| `e001618` | **ADAPT:** nur Back-Buttons für Game-Picker / Browser; **kein** `speech_chat.py` |

---

## Phase 4 — Idle-, Window-, Bubble-Fixes

| Hash | Aktion |
|------|--------|
| `bfc4cf4` | **ADAPT:** Fancy/Magic-Loop-Timeout + `_stop_fancy_idle` in [`content.py`](kinito/features/content.py) / `app.py` / `movement.py`; Chat-Hooks weglassen |
| `a0bdde3` | FULL: Fullscreen-Minimize ohne Resize in [`window_grab.py`](kinito/features/window_grab.py) + [`window_targets.py`](kinito/window_targets.py) |
| `b39bbee` | FULL: Bubble oben/unten + Hysterese in [`bubble_ui.py`](kinito/bubble_ui.py), [`speech.py`](kinito/speech.py), `movement.py` |

---

## Phase 5 — Seasonal, Robustheit, Facts

| Hash | Aktion |
|------|--------|
| `fd29d6d` | FULL: `seasonal_modifiers` in [`content/special_days.py`](content/special_days.py) + Anbindung Content/Glitch/Nudges/Mood/Movement; Content-Erweiterungen in facts/poems/nudge_lines |
| `9a5228f` | **ADAPT:** Startup-/Worker-/Persistence-Härten in `app.py`, `movement.py`, `glitch.py`, `scores.py`, Content-Fallbacks; **nicht** `llm/config.py`, `stt/voice_input.py` |
| `5ed8c59` | **ADAPT:** Fact-Variety / Repeat-Reduktion in [`content/facts.py`](content/facts.py); Overused-Phrasen lokal, nicht aus `llm_prompts` |

---

## Phase 6 — Music Player (größter Block)

Reihenfolge beibehalten:

1. **`e295716`** — Seeking, Volume-Popup, Trackliste, Shuffle-Persistenz; Assets `GameAssets/musicPlayer/list.png`, `volume.png`; Dialog/Settings
2. **`1b6da3a`** — Mute-Button (`_player_kinito_muted`) in [`music.py`](kinito/features/music.py) + Speech-Integration
3. **`6e16518`** — Button-Labels
4. **`6102726`** — Music-Comments / Resume-Ask / Settings; [`content/music_player_lines.py`](content/music_player_lines.py) existiert bereits — Diff gegen AI prüfen, nur fehlende Lines/Features nachziehen

Tests: `test_music.py`, `test_player_focus.py`, Dialog-/Settings-Tests.

---

## Phase 7 — Games

| Hash | Aktion |
|------|--------|
| `a90b894` | FULL: Memory-Schwierigkeiten 8/12/16 in [`games/memory.py`](kinito/features/games/memory.py) / `memory_ui.py` / `scores.py` + Dialog |
| `f67ae92` | FULL: `defer_if_speaking` in [`games/base.py`](kinito/features/games/base.py) |
| `2f786ae` | FULL: Hangman-Letter-Dimmen in [`hangman.py`](kinito/features/games/hangman.py) |

---

## Phase 8 — Movement- und Sprite-Paket

Chronologisch bündeln (viele Asset-Copies aus AI-Repo):

| Hash | Inhalt |
|------|--------|
| `4d027ca` | Dizzy-Lines + Follow-Tracking (`content/dizzy_lines.py`, `movement.py`) |
| `d0203bd` | Standing-Sprites ersetzen |
| `9db7f07` | Head-Pet / Blush (`GameAssets/sprites/Blushing/`, `head_stroke_lines.py`) |
| `e0133f2` | Rename `Standing2` → `Crouching` + Code/Docs |
| `0900211` | Rename Fancy → Magic Dateinamen (`Fancy.png` → `Magic.png` etc.) |
| `9bc4556` | **ADAPT:** Dizzy-Sprites + Animation in `app`/`assets`/`movement`; **kein** `llm.py`/`speech_chat` |
| `1ad3d6c` / `56ce2ec` | Hug- / Surf-Sprite-Tweaks (binär kopieren) |
| `f2a860c` / `cc35fc9` | Sleep-Animation + kein Throw im Schlaf |

---

## Phase 9 — Launcher und Docs

| Hash | Aktion |
|------|--------|
| `454c1bc` | Docs: [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md) anlegen/linken, INSTALL/README/CONTRIBUTING |
| `7da0b82` | `Start-Kinito.bat`, `Create-Desktop-Shortcut.bat` + Speech Terminal-Hide |
| `28ecc7b` | Icons unter `GameAssets/icons/`, [`tools/`](tools/), [`window_icon.py`](kinito/window_icon.py) |

---

## Phase 10 — Multi-Monitor / DPI

| Hash | Aktion |
|------|--------|
| `a48afd1` | FULL: neues Modul [`kinito/dpi.py`](ai-info/KinitoPet-Desktop-Assistant-AI/kinito/dpi.py), Early-Init in [`Kinito.py`](Kinito.py), Anpassungen `app.py` / `movement.py` / `window_targets.py` / `programs.py` |

Risikoreich — nach Movement-Stabilität (Phase 8), isoliert testen: `test_dpi.py`, `test_movement.py`, `test_window_targets.py`, `test_app_geometry.py`.

---

## Phase 11 — SFX vertiefen

| Hash | Aktion |
|------|--------|
| `1f7177f` | FULL: globales SFX-Volume (analog TTS) in Settings/Dialog/`speech.py` |
| `9eda65c` | FULL: [`kinito/sfx_channels.py`](ai-info/KinitoPet-Desktop-Assistant-AI/kinito/sfx_channels.py) + Per-Kanal-UI in Dialog/Settings/`app.py`; Tests `test_sfx_channels.py` |

Hinweis: On/Off (`fffb39c`) ist erledigt — hier nur Volume + Kanäle.

---

## Empfohlene Commit-Strategie im Zielrepo

Pro Phase **ein** Commit (oder bei Phase 6/8 zwei), Message-Stil wie bisher: `feat:` / `fix:` / `chore:` — Inhalt „Port from AI version: …“ mit Hash-Liste. Kein Cherry-Pick der AI-Commits 1:1 (MRO ohne `LLMMixin`, andere Imports).

## Definition of Done

- Alle 31 FULL + 6 ADAPT Commits inhaltlich im Ziel; 5 SKIP bewusst ausgelassen
- `pytest` grün für portierte Bereiche
- Keine neuen Imports aus `kinito.llm`, `kinito.stt`, `speech_chat`, `llm_prompts`
- Feature-Smoke: SFX-Menü, Music Seek/Mute/Comments, Memory-Difficulty, Dizzy/Blush/Wiggle, Bubble-Flip, DPI Multi-Monitor, Desktop-Shortcut

---

## Port-Run 2: 9eda65c → 2a38f3f (Nov 2026) — FORTSCHRITT

Arbeitsplan: `~/.devin/plans/plan-282bf4382dc5d73a.md` (9 Phasen, commitweise mit `git show <hash>` im Clone `ai-info/KinitoPet-Desktop-Assistant-AI`).

### Fortschritt-Stand

**Phase 1 (Content & Lines) — 8/11 portiert:**
- [x] `96c0801` ADAPT: Lines-Content kopiert; `facts.py` nutzt lokale `_FUN_FACT_OVERUSED_PHRASES` statt `llm_prompts`; `PAINT_RENAME_*` lokal beibehalten
- [x] `ed66ad5` FULL: Trivia-Recap-Toggle
- [x] `a802d3c` FULL: Color-Guess-Fensterfarbe
- [x] `ef9164c` FULL: Folder-Renames `GameAssets` → `gameAssets` (Code + `test_assets.py`)
- [x] `62fb267` FULL: Browser-Lines pro Kategorie
- [x] `cf1c870` FULL: Special-Days-/Birthday-Announce-Chance
- [x] `b1da3c6` ADAPT: Sleep-Talk/Nightmare-Lines (ohne `kinito/features/llm.py`); `_sleep_talk_enabled`, `volume_scale` in `speech.py`, `SLEEP_TALK_*`-Konstanten in `movement.py`
- [x] `6ef9394` ADAPT: Snake-Farben — `kinito/colors.py`, `kinito/features/color_settings.py` (Snake-only, kein Chat-Name), `snake_palette`, `DEFAULT_COLOR_SETTINGS`
- [x] `dc7252e` Snake-Startposition links
- [x] `600a065` Flag-Icon Minesweeper (flag.png)
- [x] `ca5da9c` Shortcut-Icon KinitoPixel.ico + build_windows_icon.py

**Phase 1 ABGESCHLOSSEN** — Commits `5c9f635` + `87e2932`, 1818 Tests grün.

**Phase 2 ABGESCHLOSSEN** — Commit `37df554` + Plan-Commit `5b1eced`; `1fb9481` geskippt (LLM-only).

**Phase 3 ABGESCHLOSSEN** — Commit `c6ce2a5`, 1872 Tests grün:
- `0ca594a`/`a104f76` Connect Four: variable Boardgröße + `ColorSettingsMixin`-Farben
- `686a81a`/`73f0883`/`7d5ac55` Minesweeper: UI-Style, Best-Time/Streak via `scores.py`
- `a2d3aee`/`210582a` Tic-Tac-Toe: Spieler-Farben, Winning-Line, Rainbow-Option
- `7292ff8`/`8cf462e`/`c0e4176` Snake: langsamer, dunklerer Kopf (`snake_palette`), crunch.wav + Credits
- `68281c0` Tetris-Preview zentriert
- `a9d3860`/`ba89634` Coin/Dice: gezeichnete Faces auf Buttons (`coin_dice_ui.py`, `show_response_buttons(images=…)`)
- `c51848e`/`1e58c29` Keep-Away-Surf bei annoyed/angry + Interrupt-Mood beim Surfen

**Phase 4 ABGESCHLOSSEN** — Commit `0e95e78`, 1941 Tests grün:
- `888f69a`/`35363a9` Sticky Notes (3 Typen, Farben, Galerie, Minimize, Recall) + Note-Date-Farbe; Interrupt-Mood-Shift wieder entfernt (nur Grumble)
- `f149a55` Sudoku (Logik+UI+Scores), `df2dcdc` Tetris-Grid-Option
- `11f4024` Battleships-Duell-Rework (2 Boards, Drag&Drop, Sunk-Lines, Schiff-Farbe, Duel-Score)
- `087ee0e` Buch-Farbvarianten (`_reading_variants`, 12 Farben, Green default)
- `613c044` Sleep-Peaking-Sprite, `f1a837c` skalierende Painting-Previews
- `e46e843` Fake-Terminal-Easter-Egg (+terminal_mult Seasonal)
- `26a85aa` ADAPT: Paint-Requests + Best-Friend-Frage, **ohne** `_vision_looks_like_kinito`/Ollama (Fallback-Pools)
- `0c70ee6` SKIP: rein LLM/Vision-Längen

**Phase 5 ABGESCHLOSSEN** — Commit `bb067b9`, 1942 Tests grün:
- `b53d077` ADAPT: UI-Thread-Marshalling (speak/interrupt/drag/idle-actions), Glitch+BSOD+Window-Grab-Worker, GLITCH_MAX_PIXELS, Drag-Cleanup. `kinito/features/llm.py`-Hunks geskippt.
- `b5e9881` ADAPT: `_submit_audio_task`-Audio-Worker (play_sfx/play_mp3/stops), TTS-Teardown-Daemon, SendMessageTimeoutW/IsHungAppWindow in app_context+window_targets, `_speech_thread`-Join-Fix. ollama_client-Hunks geskippt.
- `fd6163b` Nudge-Test wraplength statt Pixel, `74a7cd3` RPS-Hand-Symbole ✊✋✌ (+move_names-Mapping)

**Phase 6 ABGESCHLOSSEN** — Commit `00bb532`, 1996 Tests grün:
- `6473c33` Notes-Listen/Checklisten (•, 1., ☐/☑, Enter/Tab/Click)
- `544ed71` Surf-Serialisierung (`_surf_move_token`, `_run_surf_movement`, Stall-Timeout)
- `c64b13b` `browser_use_system`-Setting + webbrowser-Fehlerlinie; `bf61f45` kaputte Links
- `4e1d735` Sprite beim Menü-Öffnen behalten (preserve_sprite bei Dialogen)
- `262458a` Text-Size-Setting (8–24) + `clamp_text_size` + `text_settings.py`
- `020b956` ADAPT: Hug-Frames-Animation, `_begin_hug_after_speech`, SPEECH_LOCK_TIMEOUT_S=2.0, `end_hug` bei Bubble-Close. llm.py/`ai_hint`/`_activate_pending_visuals`→HugMixin, test_llm_mixin geskippt.
- `12ecbc6` Thinking2.png; Fix: `PLAYER_FOCUS_ON_LINES`-Poolname
- `e299650`/`2b6a4a0`/`619ecd5`/`3f45eb7`/`91944c3`/`726776f`/`4079a5f`/`7955766`/`0bb5649`/`2072365`/`29c9143`/`e61696a` = AI-only SKIPs (bereits im Plan)

**Phase 7 ABGESCHLOSSEN** — Commit siehe unten, 2034 Tests grün:
- `19a22a2`/`e9d39f5` Retry-Menüs Quick Games (RPS/Number/Dice/Coin) + mood-Retry-Suffixe; `find_dialog_spec` erkennt `GAME_PLAY_AGAIN_BY_MOOD`-Suffixe; `_cancel_quick_game` räumt Spielzustand bei Menü/Bubble-Close
- `578229b` Hug-Feinschliff: stale thinking/talking-Frames blockiert (`_speech_epoch`/`_talk_sprite_mode`-Check in `_idle_animation_tick`)
- `9d0a644` Menü-Klicks ohne Interrupt-Lines (`find_dialog_spec`-Check auf Menu-Marker in `_maybe_notice_interruption`); Surf-Interrupts nutzen `SURF_INTERRUPT_*`-Pools, Context bleibt über spätere Speech erhalten
- `acdec7f` Standing-Sprite bei Creepy-Poem (`_talk_sprite_mode == "standing"` bei `long_bubble`+Whisper-Voice)
- `35618d6` `BUTTON_POEM` "Poem" im Actions-Menü (+menu_visibility, Handlers)
- `955112b` Begleitmusik endet mit Bubble: `ACCOMPANIMENT_FADE_MS=1500`, `_bubble_fade_timer`, `fade_speech_accompaniment_music` in app.py
- `62b9e04` Timer-Dauer-Parsing: `_parse_reminder_duration` (MM:SS, H:MM:SS, h/m/s-Suffixe, bare Zahl=Minuten); Prompts aktualisiert
- `c043813` Pageturn-Sound-Guards: `_reading_sprite_on_screen`, busy-Checks in `_run_surf_movement`/Mouse-Follow-Think
- `1be8141` Bubble-Härtung: Try/Except um Creation+Dialog-UI (Text-only-Fallback), Reveal-Retry bis 6× (`BUBBLE_REVEAL_MAX_ATTEMPTS`), `_abandon_speech_bubble` gegen unsichtbare Ghosts, `_has_active_speech_bubble` überall

**Phase 8 ABGESCHLOSSEN** — Commit `20c06ab`, 2070 Tests grün:
- `3a705f1` Kinito schreibt eigene Sticky Notes (`author`, `KINITO_NOTE_CONTENTS`, Toggle, creepy Open-Lines)
- `11f3703` Note-Style-Previews in My Notes (Canvas, einheitliche Größe, Footer unten)
- `44acaf4` 2 Lines angepasst (memory.py-Hunk N/A — Block existiert lokal nicht)
- `e1b1799`/`f137c38` SKIP: Saved-Websites-/Chat-Actions-Infrastruktur existiert lokal nicht (AI-only)
- `92c1352` Toolchain-Docs Python 3.14 + `pygame-ce>=2.5.6` + `.venv-py312rc3`-Exclude
- `5805f26` Activities-Panel (`activity_weights.py`, `activity_settings.py`, Slider 0–100%, `_activity_chance_mult` in allen Triggern); Ad-Popups als eigener Toggle `_ads_enabled`; Cursor/Mini/Crash-Assets
- `cba7d8c`/`da5c1b9` Cursor-Styles (`kinito/cursors.py`, SetSystemCursor/Restore, `cursor_settings.py`, Cursor-Picker mit Bildern); Sleep-Sprites; HANDLE-argtypes-Fixes
- `933e42f`/`e513a29` 3 Crash-Varianten (`CRASH_IMAGE_VARIANTS`, transparentes `kinitoHead`-Overlay via `-transparentcolor`, `creature.png`)
- `265912a` Battleships-SFX (cannon/explosion/splash, Checkbuttons, Channel-Defaults 70, `channel_default_volume`)

**Phase 9 ABGESCHLOSSEN** — Commit `9e489a4`, 2175 Tests grün, ruff sauber:
- `d8cfe5f` Mini-Pets-Basis (`kinito/features/pets.py`, MiniPet-Toplevels, State-Machine follow/wander/sleep/dance/leave, Drag+Flip, Send-away/-all-home, Settings→Pets-Panel, Pets-Toggle, `pets_max_count`/`pet_enabled_sprites`)
- `cbea3df`/`99f08a3` Sleep-Sprites+Overlap, Wander-and-Rest, Shutdown-Hop, `pets_spawn_at_startup`+`pet_startup_sprites`-Persistenz
- `26bf16a`/`2d1d935`/`500d116` Movement-Polish, `kinito/window_targets.py`, Taskbar-/Sprite-Fixes
- `f852a5c` Hug-Squeeze-Animation (HUG_HOLD/SQUEEZE/SWAP)
- `96515b5`/`284ff3a`/`66a7d7c` Leapfrog/Social-Behaviors, `_update_pet_look`, Piggy-Fix
- `02dee7c`/`9ca5c34` Bomp-Sound (Channel war schon da), Pet-Interactions heben Mood
- `f2ce0b5` `content/pet_lines.py`, `_maybe_react_to_pet`, `os._exit(0)` nach mainloop
- `2a38f3f` Blink-Sprites/-Animation (`blink_path` in `list_mini_sprites`)
- `7ff14c7` README Sticky-Notes-/Mini-Pets-Abschnitte (ohne AI-/Chat-/Ollama-Teile)
- Hinweis: AI-Repo hat Case-Split `GameAssets/`↔`gameAssets/` — lokal alles unter `gameAssets/`
- Fix: Duplikat-Schäden aus Phase-8-Skriptläufen in `settings_store.py`/`test_sticky_notes.py` bereinigt

**PORT KOMPLETT** — alle 109 Commits `9eda65c..2a38f3f` abgearbeitet (portiert, adaptiert oder bewusst übersprungen).

### Port-Konventionen (wichtig)
- AI-Clone: `ai-info/KinitoPet-Desktop-Assistant-AI` auf `2a38f3f`; Diffs via `git show <hash>` dort
- Dateien vom AI-Stand sind CRLF/BOM; Ziel nutzt LF — beim Kopieren normalisieren
- `speak()` ohne `ai_hint`; `skip_ai=True` ok (wird lokal ignoriert)
- Skip: `kinito/llm/`, `kinito/stt/`, `speech_chat.py`, `llm_prompts.py`, `emoji_picker.py`, Vision/Kamera, chat_name_color, `_resolve_chat_user_label`
- Pro Phase ein Commit: `feat: port <thema> from AI version` + Hash-Liste
