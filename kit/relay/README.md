# Jarvis relay (Telegram <-> Capy API)

A small long-polling bridge so you can text Jarvis from Telegram on your phone and get Capy's replies (plus send photos of homework). This is the optional Tier 1 from [`../../docs/jarvis-build-playbook.md`](../../docs/jarvis-build-playbook.md); API turns need a connected model (free-with-ads cannot run from the API).

## Setup
1. Copy this folder to `C:\Users\you\jarvis-relay\`.
2. Copy `.env.example` to `.env` and fill in:
   - `TELEGRAM_BOT_TOKEN` from @BotFather (`/newbot`)
   - `ALLOWED_TELEGRAM_USER_ID` from @userinfobot (locks the bot to you)
   - `CAPY_API_KEY` from capy.ai → Settings → API
   - `CAPY_MODEL_ID` for a model your connected Claude/Codex subscription or BYOK key covers (free-with-ads cannot run from the API)
   - optional `CAPY_PROJECT_ID`, `CAPY_CAPTAIN_ID`, and the `CAPY_DEVICE_*` block to run on your PC for no machine-time charge
3. `pip install -r requirements.txt` (only `requests`).
4. Verify: `python relay.py --check` — checks the bot token, the Capy key, and prints the model/device settings.
5. Run: `python relay.py`, then message the bot on Telegram ("hey").
6. Autostart at logon: `powershell -ExecutionPolicy Bypass -File .\install-task.ps1` (registers the "Jarvis Relay" scheduled task and starts it). Logs go to `relay.log`.

## Commands in Telegram
- `/new` — start a fresh Capy thread
- `/status` — show the current thread id and status
- `/help` — quick help

## How it works
- First message in a chat creates a Capy thread (`POST /threads`); later messages go to the same thread (`POST /threads/{id}/message`) so Jarvis keeps context.
- Photos/documents are downloaded from Telegram, declared and PUT to Capy (`POST /files`), and attached to the message.
- The relay polls `GET /threads/{id}` and `GET /threads/{id}/messages?after=cursor` until the turn is idle/failed (or the timeout passes), then forwards new assistant text to Telegram in chunks under 4096 characters.
- If a turn is still running at timeout, it says so and forwards the rest with the next message.

## Troubleshooting
- `402 PaidFeatureUnavailable` / "Cloud machines need credits or a plan": set the `CAPY_DEVICE_*` variables (runs on your PC) or add a plan/balance.
- `ModelSelection.Rejected`: `CAPY_MODEL_ID` isn't runnable by the key's principal — pick a model your connected subscription/key covers, or leave it blank to use the default.
- Nothing replies: run `python relay.py --check`; make sure `.env` is next to `relay.py`; check `relay.log`.
- Device target rejected: try `CAPY_DEVICE_WORKSPACE_KIND=worktree` with a git repo root, or remove `CAPY_DEVICE_ID` to run on the cloud.

## Scheduled briefings (`--brief`)
`python relay.py --brief` sends the default morning-brief prompt into the chat's Capy thread, waits for the reply, and posts it to Telegram. Pass custom text (`python relay.py --brief "Weekly review: ..."`) or `--chat-id <id>`; otherwise it uses `TELEGRAM_CHAT_ID` or the first chat in `state.json`.

Register it with Windows Task Scheduler, for example weekdays at 06:30:
```
schtasks /Create /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 06:30 /TN "Jarvis Morning Brief" /TR "\"<path to pythonw.exe>\" \"C:\Users\you\jarvis-relay\relay.py\" --brief"
```
Run it once by hand with `schtasks /Run /TN "Jarvis Morning Brief"` and check `relay.log`.
