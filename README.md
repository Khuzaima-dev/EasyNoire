# EasyNoire

A Mafia / Werewolf game simulator with LLM integration for scenarios.

> **Project status:** under development — currently at **Phase 1**.

## What it is

EasyNoire runs a host-driven game of Mafia in the terminal. One person acts as the
host and drives each round: hidden roles are assigned automatically, the mafia
pick a victim, optional Doctor and Detective roles act, everyone votes, and the
win condition is checked at the end of the round.

Custom scenario text can be supplied so events (a kill or a save) are described
with your own flavor text. When custom scenarios are off, each round's summary is
sent to Gemini (`ai_api.py`) and the generated scenario text is shown instead.

## Features

- Random role assignment: Mafia, optional Detective, optional Doctor
- Default impostor count (1 per 5 players, rounded up) or a custom count
- Night phase: mafia kill, doctor save, detective investigation
- Day phase: voting with tie detection and elimination
- Win conditions: Civilians win when all mafia are dead; Mafia win when they
  reach parity with the remaining players
- Custom scenario events loaded from `scenarios/custom_scenarios.json`
- A command-line helper to add new scenarios

## Getting started

Requirements: Python 3.x. Custom-scenario games need no extra packages.
LLM-generated scenarios additionally need `google-genai` and an API key file,
and are imported only when that mode is used. If the API call fails, the game
falls back to the plain round summary.

Run the game:

```powershell
python main.py
```

You will be asked, in order:

1. Whether to use custom scenarios (`y`/`n`)
2. Number of players
3. Whether to use the default number of mafia, or enter a custom count
4. Whether a Detective is in the game
5. Whether a Doctor is in the game
6. A name for each player

Each round then prompts for the mafia's target, the doctor's save (if present),
the detective's check (if present), and every surviving player's vote.

## Custom scenarios

Add a scenario with the helper script:

```powershell
python add_custom_scenarios.py
```

It asks for an event (`kill` or `save`) and the event text. Use `{victim}` in the
text as a placeholder for the killed player's name. Scenarios are stored in
`scenarios/custom_scenarios.json` in this format:

```json
[
  {
    "id": 0,
    "event": "kill",
    "event_text": "{victim} met an unfortunate end."
  }
]
```

When custom scenarios are enabled, a matching scenario is picked at random each
round. If none match, the plain round summary is shown.

## LLM integration (work in progress)

`ai_api.py` is an early experiment using the Gemini API:

- Install the dependency: `pip install google-genai`
- Put your API key in `api_key.txt` next to the script (it is gitignored)
- Test it directly with `python ai_api.py`, or just run `python main.py` and
  answer `n` to custom scenarios

> Note: never commit `api_key.txt`. It is listed in `.gitignore`; stage files
> explicitly (`git add ai_api.py main.py README.md`) instead of `git add .`.

## Roadmap

- **Phase 0** — host using the program to control a game
- **Phase 1** — game state and LLM-generated scenario output, custom prompts/scenarios ← we are here
- **Phase 2** — hostless game
- **Phase 3** — networking
- **Phase 4** — UI
- **Bonus 1** — TTS narration
- **Phase aislop** — cringe generated images
