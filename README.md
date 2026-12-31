# capy-student-kit

A drop-in [Capy](https://capy.ai) Captain kit and three playbooks for using Capy beyond coding as a high-school student: a phone-reachable assistant ("Jarvis") for homework help, SAT prep, scholarships, internships, college research, and paid side work — with memory that survives across days and guardrails that keep a human at the send/submit button.

Everything here is plain Markdown, CSV, and one optional Python script. No build step, and no API keys are needed for the free path.

> Based on research run in December 2026 with the author's Capy Captain (three parallel crew research threads on practical non-coding Capy use cases), then turned into a public, fill-in-the-blanks template. Capy details were checked against [docs.capy.ai](https://docs.capy.ai) in December 2026 — Capy ships fast, so re-check the docs before relying on a specific limit or price.

## Quickstart (5 moves, about 15–20 minutes the first time)

1. **Create a project and a Jarvis Captain on your PC.** In the Capy app: **Projects → New project**, name it `Jarvis` (no repositories needed). Then **New Captain** → name **Jarvis** → project **Jarvis** → machine **This PC** (device threads have no machine-time charge) → model **DeepSeek V4.1 Flash (free with ads)** or **GLM-5.3-Flash (free with ads)** → access **Only specific people → you**.
2. **Paste the rules.** Open the Captain's **Instructions** pane and paste [`kit/captain/AGENTS.md`](kit/captain/AGENTS.md) and [`kit/captain/CREW.md`](kit/captain/CREW.md). Crew threads read `CREW.md`, not `AGENTS.md` — you need both.
3. **Put `profile.md` and the memory seeds in the Captain's Drive.** Copy the contents of [`kit/drive/`](kit/drive/) into the Captain's Drive root, keeping the same paths: `profile.md`, `deadlines.md`, `memory/log.md`, `sat/`, `pipeline/`. Fill in [`profile.md`](kit/drive/profile.md) first — it is what makes every answer personal.
4. **Add the 7 skills.** For each folder in [`kit/drive/skills/`](kit/drive/skills/), create `skills/<name>/SKILL.md` in the Captain's Drive (ask Capy: "Create these skills in the Jarvis Captain's Drive from these files" and paste each `SKILL.md`, or upload them in the Captain's Files tab): `sat-coach`, `homework-partner`, `scholarship-scout`, `internship-scout`, `cold-email`, `essay-editor`, `weekly-review`.
5. **Message Jarvis from your phone.** Open `capy.ai` in your phone browser (iPhone: Share → Add to Home Screen for push notifications; or the iOS app), then send:

   > Jarvis, read profile.md and deadlines.md, then give me my plan for today: top 3 tasks, any deadline in the next 7 days, and one 20-minute SAT block. Keep it under 120 words.

**Check it worked (60 seconds):**

- The ad shows above the composer — you are on a free-with-ads model and the turn is $0. (No ad means the turn started on a surface that cannot use the free models; see [The free-with-ads rule](#the-free-with-ads-rule).)
- Jarvis quotes a fact from `profile.md` instead of asking who you are.
- Send "Remember that my SAT date is [date] and my target score is [score]. Update sat/plan.md." — it should edit the file in its Drive.
- Ask it to send an email for you: it should draft it and wait for your explicit OK.

The full walkthrough (verification checklist, troubleshooting, Google Workspace MCP, the optional Telegram relay, group-chat bots, scheduled briefings) is in [`docs/jarvis-build-playbook.md`](docs/jarvis-build-playbook.md).

## What's inside

| Path | What it is | Where it goes |
|---|---|---|
| [`kit/captain/AGENTS.md`](kit/captain/AGENTS.md) | Jarvis's persona, priorities, phone brevity, Socratic homework rules, never-submit guardrails, memory rules | Captain's **Instructions** pane |
| [`kit/captain/CREW.md`](kit/captain/CREW.md) | Rules every crew thread reads: cite sources with URLs, draft only, compact reports, say what changed in trackers | Captain's **Instructions** pane |
| [`kit/drive/profile.md`](kit/drive/profile.md) | Student profile template — the one file that makes every answer personal | Captain's Drive root |
| [`kit/drive/deadlines.md`](kit/drive/deadlines.md) | Deadline tracker seed (every row needs a source link and a date checked) | Captain's Drive root |
| [`kit/drive/sat/`](kit/drive/sat/) | `plan.md`, `error-log.csv`, `progress.md` — SAT state | Captain's Drive, `sat/` |
| [`kit/drive/pipeline/`](kit/drive/pipeline/) | `brag-sheet.md`, `opportunities.csv`, `money-offers.md`, `college-list.md` | Captain's Drive, `pipeline/` |
| [`kit/drive/memory/log.md`](kit/drive/memory/log.md) | Append-only session log so Jarvis remembers decisions across threads | Captain's Drive, `memory/` |
| [`kit/drive/skills/`](kit/drive/skills/) | Seven skills: `sat-coach`, `homework-partner`, `scholarship-scout`, `internship-scout`, `cold-email`, `essay-editor`, `weekly-review` | Captain's Drive, `skills/<name>/SKILL.md` |
| [`kit/relay/`](kit/relay/) | Optional Telegram ↔ Capy API bridge (Python, long polling, photo upload, `--brief` scheduled briefings). Needs a connected model — free-with-ads cannot run from the API | A folder on your PC, not the Drive |
| [`docs/jarvis-build-playbook.md`](docs/jarvis-build-playbook.md) | Playbook 1: Tier 0 Captain, Tier 1 Telegram relay, group-chat bots for friends, scheduled daily briefings, chat-surface comparison | Read on GitHub |
| [`docs/sat-study-loop.md`](docs/sat-study-loop.md) | Playbook 2: the 25–40 minute daily SAT loop — warm-up re-tests, focus block, error log, clone check, spaced re-testing, weekly review | Read on GitHub |
| [`docs/opportunities-and-money-playbook.md`](docs/opportunities-and-money-playbook.md) | Playbook 3: scholarships, internships and summer programs, college research, and paid side work — one pipeline, four lanes | Read on GitHub |
| [`kit/README.md`](kit/README.md) | The copy-to-Drive map for the kit | Read on GitHub |
| [`PUBLISHING.md`](PUBLISHING.md) | Exact `git` / `gh` commands to create and push this repo | For the author |

## The free-with-ads rule

This is the one constraint that shapes the whole kit:

- **Free-with-ads models (GLM-5.3-Flash, DeepSeek V4.1 Flash) only run in threads you message from the Capy web or desktop app** — including a Captain, its crew threads, and subagents, as long as you message from the app. Message Jarvis from `capy.ai` in your phone browser (or the desktop app) and the ad above the composer keeps it free.
- **Slack, Linear, the API, the CLI, and automations cannot run the free models.** A turn started there fails and asks for another model. The Telegram relay in `kit/relay/` is in this group: it needs a connected model.
- **US, Canada, UK, and Australia only, and No ZDR** — the ad partner may keep conversation data to match ads. Do not paste passwords, SSNs, tax returns, or financial-aid documents into free-with-ads threads.
- **Device threads on your PC have no machine-time charge** — the PC must be on and the desktop app running; if it sleeps, the thread waits up to 24 hours and resumes on reconnect. Cloud machines bill Capy credits while awake.
- **Connected subscriptions and API keys work on every plan, including Free, with no markup** (Claude, Codex, Copilot, SuperGrok; Anthropic, OpenAI, OpenRouter, Google, xAI, and other providers). They are what make Slack, the API, the Telegram relay, and automations possible at $0 tokens — but automations and cloud threads still need a plan or balance for machine time.

Details: [Models & pricing](https://docs.capy.ai/models-and-pricing) · [Desktop app & device threads](https://docs.capy.ai/desktop) · [Automations](https://docs.capy.ai/automations).

## What Capy can't do (as of December 2026)

- **Run free-with-ads models outside the Capy app** — Slack, Linear, the API, the CLI, and automations need a connected model.
- **Native Telegram, Discord, or iMessage integration.** Slack and Linear are native; Telegram and Discord need custom code against the API (the relay in [`kit/relay/`](kit/relay/) is the Telegram starting point); iMessage/WhatsApp/SMS only through third-party MCP plugins (Photon, Twilio) with their own pricing and terms.
- **Automations without a project, a connected model, and a cloud machine (plan or balance).** Triggers are schedule, GitHub, Slack, incoming webhook, and on-demand — there is no native Linear or Sentry automation trigger.
- **A Captain without a project** is not documented to run crew work or automations.
- **Log into school or application portals** (Schoology, Infinite Campus, Naviance, Common App, and the like) or **submit, send, or pay on your behalf.** You sign in, export or screenshot, drop files in a folder; Capy researches, drafts, and tracks. It never sends email, submits an application, or pays a fee for you.
- **Be a source of truth.** Verify deadlines, eligibility, and prices at the official source; the kit's rules require a URL and a date checked.
- **Control the desktop on paired Windows devices.** Shell, files, and the browser tool work; desktop screen control reports `none` on Windows device threads.
- **Be a reliable alarm clock from a device thread.** Timers and watches only fire while the PC is online; an offline device thread waits up to 24 hours.
- **Drive your personal phone.** Cloud phones (Pro+ only) are app-testing devices, not a way to control your own phone.

## Optional extras

- **Telegram on your phone (Tier 1):** copy [`kit/relay/`](kit/relay/) to your PC, fill in `.env`, and run `python relay.py`. Photos of worksheets work; `--brief` plus Windows Task Scheduler gives you a scheduled morning brief. See [`kit/relay/README.md`](kit/relay/README.md) and Playbook 1.
- **A group-chat bot for friends:** invite friends to your Capy org and share a Captain — about 20 minutes, no code. See Playbook 1, Build 2.
- **Scheduled briefings:** a native Capy automation (needs a project, a connected model, and machine time) or the relay's `--brief` mode. See Playbook 1, Build 3.
- **Google Workspace MCP servers** (Gmail, Calendar, Drive, Docs, Sheets, Tasks; free personal tier) let Jarvis read email and add real Calendar events and Tasks. See Playbook 1, step 6.

## Credits and sources

- **Capy docs** — the facts about Capy in this repo were checked against [docs.capy.ai](https://docs.capy.ai) in December 2026: [Captains](https://docs.capy.ai/captains), [Skills](https://docs.capy.ai/skills), [Instructions](https://docs.capy.ai/instructions), [Capy Drive](https://docs.capy.ai/drive), [Models & pricing](https://docs.capy.ai/models-and-pricing), [Desktop app](https://docs.capy.ai/desktop), [Automations](https://docs.capy.ai/automations), [Async work](https://docs.capy.ai/async-work), [Machines](https://docs.capy.ai/machines), [Slack](https://docs.capy.ai/integrations/slack), [MCP](https://docs.capy.ai/integrations/mcp), and the [API reference](https://docs.capy.ai/api-reference/overview).
- **Research behind the playbooks** (run with the author's Capy Captain in December 2026; internal notes, not included in this repo): a capability audit of 33 Capy capabilities with requirements and limits; 21 evidence-labelled real-world use-case patterns with sources; a student-life map of school tools, dates, clubs, and setups with sources; and the synthesized leverage playbook that ranked the use cases.
- **Dated outside facts** (SAT dates, program deadlines, prices, club details) were checked against official pages in December 2026 and appear here only as examples — always re-verify at the source.

## License

MIT — see [`LICENSE`](LICENSE). The MIT license covers the whole repo (templates, code, and the written playbooks in `docs/`); if you reuse the playbooks or kit publicly, a link back and credit to Janmejay Khandelwal is appreciated.

## Author

[PLACEHOLDER: Janmejay Khandelwal · GitHub handle · X handle]

Ready to publish? Follow [`PUBLISHING.md`](PUBLISHING.md) — it has the exact `git` and `gh` commands.
