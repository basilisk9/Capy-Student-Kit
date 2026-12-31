# Playbook 1 — Jarvis: phone-reachable assistant, study/homework partner, group-chat bot, and daily briefing

*Part of **capy-student-kit**. Capy details were checked against [docs.capy.ai](https://docs.capy.ai) in December 2026 — re-check the docs before relying on a specific limit or price. Paths and commands use Windows examples (`C:\Users\you\...`); swap in your own folder and Python paths.*

**Goal:** one place on your phone to text Jarvis for anything — homework help, SAT drills, deadlines, research, drafts, reminders — with memory that survives across days, and a Jarvis that can actually *do* things (search, read your email/calendar, fill forms, write files) instead of just chatting.

Two routes, same brain:

| | Tier 0 — Capy-native Jarvis Captain | Tier 1 — Telegram Jarvis relay |
|---|---|---|
| Phone app | Capy in phone browser (iPhone: Add to Home Screen for push) or iOS TestFlight app | Telegram (any phone, lock-screen replies, photos) |
| Setup time | ~20 minutes, no code | ~1–2 hours, one Python script (included) |
| Model cost | $0 with free-with-ads models | Needs a connected Claude/Codex subscription or BYOK key (free Google AI Studio key works) |
| Machine cost | $0 on This PC device threads (PC must be on) | $0 on This PC via API `device` target; cloud threads need plan/credits |
| Best for | getting Jarvis live today; full Captain crew, Drive memory, skills | a real chat app on the phone, photos of worksheets, notification-driven study |

**Recommendation:** build Tier 0 today; add Tier 1 after you connect one model key. Both use the same Jarvis instructions, skills, and Drive memory files in `kit/captain/` and `kit/drive/`.

---

## Tier 0 — Jarvis Captain on This PC (recommended first)

### What you get
A Captain named **Jarvis** with its own Drive, skills, and crew. Text it from your phone browser; it answers with free-with-ads models (ad above the composer), runs work on your PC at no machine-time charge, and keeps long-term memory in its Drive (`profile.md`, `deadlines.md`, `memory/log.md`, `sat/`, `pipeline/`). It can spawn crew threads for research, quiz you, read photos of worksheets, and draft emails/essays — but it never submits or sends anything without your OK.

### Step-by-step (about 20 minutes)

1. **Create a project for Jarvis** (Captains need one).
   In the Capy app → Projects → New project, name it **Jarvis** (or reuse an existing personal project if you prefer one bucket). Add no repositories. If you want crew threads to run on your PC, open Settings → Projects & setup and link a folder on this PC for the project (a new empty folder such as `C:\Users\you\jarvis` works).
2. **Create the Captain.**
   New Captain → Name: **Jarvis**; Description: "Phone-reachable assistant and study partner: school, SAT, scholarships, internships, side income, and daily admin."; Project: **Jarvis**; Machine: **This PC** (so crew threads run on your device with no machine-time charge); Model: **DeepSeek V4.1 Flash (free with ads)** or **GLM-5.3-Flash (free with ads)**; Access: **Only specific people → you** (or Everyone at your organization — it's just you right now).
   - Why the device machine: cloud crew threads bill machine minutes; device threads don't. The tradeoff is the PC must be on and the desktop app running — if it sleeps, a device thread waits up to 24 h and resumes when the PC reconnects. The Captain's own chat still answers from the cloud; only crew work waits.
3. **Paste Jarvis's rules.** Open the Captain's **Instructions** pane (Captain settings → Instructions):
   - `AGENTS.md` ← `kit/captain/AGENTS.md` (the Captain's own rules: persona, priorities, phone brevity, Socratic homework, never-submit guardrails, memory rules).
   - `CREW.md` ← `kit/captain/CREW.md` (rules every crew thread reads: cite sources with URLs, never send/submit, compact reports, update the tracker). Remember: crew threads read `CREW.md`, not `AGENTS.md`.
4. **Add the skills.** In the Captain's Drive, create `skills/<name>/SKILL.md` for each folder in `kit/drive/skills/`:
   - `sat-coach` — daily drill loop, error log, spaced re-test, weekly timed section.
   - `homework-partner` — Socratic tutoring from text or a photo, hints ladder, one follow-up practice question.
   - `scholarship-scout` — verified scholarship discovery into `pipeline/opportunities.csv`.
   - `internship-scout` — internships, summer programs, research, paid gigs.
   - `cold-email` — 120–150 word personalized outreach + follow-ups, draft only.
   - `essay-editor` — critique for specificity and voice, never fabricate.
   - `weekly-review` — Sunday plan and tracker cleanup.
   (Ask Capy: "Create these skills in the Jarvis Captain's Drive from these files" and paste each SKILL.md, or upload them in the Captain's Files tab.)
5. **Seed the memory files** in the Captain's Drive (copy the contents of `kit/drive/` to the Captain's Drive root, keeping the same paths):
   - `profile.md` — fill in school, grade, classes, GPA, test dates, activities, goals, constraints. This is what makes every answer personal.
   - `deadlines.md` — running list of school, SAT, scholarship, internship deadlines.
   - `sat/plan.md`, `sat/error-log.csv`, `sat/progress.md` — SAT state.
   - `pipeline/brag-sheet.md`, `pipeline/opportunities.csv` — scholarship/internship/money pipeline.
   - `memory/log.md` — append-only session summaries so Jarvis remembers decisions across threads.
6. **Connect Google Workspace MCP servers (optional but high-leverage).**
   The free personal tier of the Google Workspace MCP servers (Gmail, Calendar, Drive, Docs, Sheets, Tasks; 5,000 requests/day/product, no billing account) is enough: Jarvis can read email, add Calendar events, create Tasks for deadlines, and pull Docs. Add them under Settings → MCP & plugins as **Only you** servers. Keep them on the Jarvis Captain / your personal scope so other people's threads don't inherit them.
7. **Open Jarvis on the phone.**
   - iPhone: install **Capy Beta** from TestFlight, or open `capy.ai` in Safari and **Add to Home Screen** for push notifications.
   - Android: open `capy.ai` in Chrome (no native Android app yet).
   - **Important:** message Jarvis from the **web app in the browser** if you want the free-with-ads models — the docs tie free versions to the Capy web or desktop app. If the mobile app refuses the free model, switch to the browser.
   - Turn on notifications in Settings → Notifications so you get pinged when Jarvis finishes or needs you.
8. **Run the first conversation.** Send from the phone:
   > Jarvis, read profile.md and deadlines.md, then give me my plan for today: top 3 tasks, any deadline in the next 7 days, and one 20-minute SAT block. Keep it under 120 words.
   Then test the study partner:
   > Quiz me on one SAT math question at a time. Wait for my answer, tell me if I'm right, and if I'm wrong explain the trap and give me a similar one.
   Then test memory:
   > Remember that my SAT test date is [date] and my target score is [score]. Update sat/plan.md.

### Daily usage patterns (text these from the phone)
- **Morning brief:** "Jarvis, morning brief: today's classes and deadlines, one SAT focus, one application task."
- **Homework partner:** photo of the problem + "Don't give me the answer yet — give me one hint." (Socratic by rule; say "show full solution" when you want it.)
- **Deadline capture:** "Add [thing] due [date] to deadlines.md and Google Tasks."
- **Essay/email draft:** "Draft a 130-word cold email to [company] about [role] using my brag sheet. Draft only — don't send."
- **Research errand:** "Find 5 scholarships for a high-school junior in [YOUR STATE] with a coding portfolio, verify each deadline on the official page, and add them to opportunities.csv with links."
- **Weekly review (Sunday):** "Run weekly-review."
- **End of session:** "Summarize what we did in 3 lines and append it to memory/log.md."

### Verification checklist
- [ ] From the phone browser, Jarvis replies and the ad shows (free model is working).
- [ ] It can quote a fact from `profile.md` and update a Drive file.
- [ ] A crew thread starts (e.g., ask for scholarship research) and appears in the Captain's crew; on This PC it runs with no machine-time charge.
- [ ] A photo of a worksheet sent in chat gets read and discussed.
- [ ] Asking it to "send this email now" triggers the guardrail: it drafts and asks for explicit confirmation instead.

### Troubleshooting
- **"Free model unavailable / choose another model"** — the turn started outside the Capy app (Slack, API, automation) or from a surface that doesn't show the ad. Message from capy.ai in the browser, or switch to a connected model.
- **Crew work stuck "waiting"** — the PC is asleep or the desktop app is closed. Wake the PC / open the app; device threads wait up to 24 h. Or ask Jarvis to "run this one on a cloud machine" (costs machine minutes).
- **Captain needs a project** — create/move it into the Jarvis project.
- **Privacy** — free-with-ads models are No ZDR (the ad partner may keep data). Don't paste SSNs, tax returns, passwords, or financial-aid documents into free threads; switch that thread to a connected subscription model, or keep those documents in a separate Captain/thread.

---

## Tier 1 — Telegram Jarvis via Capy API (real chat app + photos)

### Why Telegram
Free, instant, native app on any phone, lock-screen replies, easy photo sharing (snap a worksheet and send it), and no workspace admin like Slack. It works while the Capy app is closed because the relay script on your PC talks to both Telegram and the Capy API.

### Architecture

```
Telegram app (phone)
   │  long polling (no public URL, no port forwarding)
   ▼
relay.py on your PC ──►  POST https://api.capy.ai/api/v1/threads        (first message: create thread on device)
   ▲                     POST .../threads/{id}/message                  (later messages; files attached via POST /files)
   │                     GET  .../threads/{id}/messages?after=cursor   (poll transcript)
   └──────────── reply ◄─ GET  .../threads/{id}                        (wait for idle/failed/waiting)
```

- The relay keeps one persistent Capy thread per Telegram chat (stored in `state.json`); `/new` starts a fresh thread, old one stays in Capy.
- Photos/documents are downloaded from Telegram, uploaded to Capy with `POST /files` (presigned PUT), and attached to the message with `files: [{fileId, name}]` — Capy's agent sees the image and can read the worksheet.
- Runs as a normal Python process; `run_jarvis.bat` loads `.env` inside the script, and `install-task.ps1` registers it to start at Windows logon so it survives reboots.

### Prerequisites (one-time)
1. **Telegram bot:** message **@BotFather** → `/newbot` → copy the token into `TELEGRAM_BOT_TOKEN`.
2. **Capy API key:** capy.ai → Settings → API → create a key (copy it once; it starts with `capy_`) → `CAPY_API_KEY`.
3. **A model the API can run** (free-with-ads cannot run from API turns):
   - If you have a Claude Pro/Max subscription (Claude Code or otherwise): Settings → Models → Add a connection → Claude → run `claude setup-token` on your PC and paste the token. Then set `CAPY_MODEL_ID=anthropic/claude-sonnet-5-6` (or whatever your plan covers).
   - Or add a free Google AI Studio API key (or OpenRouter key) in Settings → Models → Add a connection → Google / OpenRouter, and set `CAPY_MODEL_ID` to that provider's model id. Tokens are free/no markup; Capy never charges for BYOK tokens.
   - Check the exact model id in Settings → Models or the docs' model table; a rejected model returns `ModelSelection.Rejected` and never silently falls back.
4. **Optional project + Captain:** `CAPY_PROJECT_ID` (your Jarvis project id) and `CAPY_CAPTAIN_ID` if you want relay threads to report into the Jarvis Captain. For memory and skills, the relay's thread should either be in the Jarvis Captain's project with the Captain's Drive available, or use a project whose Drive has the same `AGENTS.md`/skills/memory files.
5. **$0 machine time on your PC:** set `CAPY_DEVICE_ID` to your device id (Settings → Devices) and `CAPY_DEVICE_WORKSPACE_ROOT` to a folder on your PC (plus `CAPY_DEVICE_WORKSPACE_KIND=linked`). The desktop app must be running and the PC online. If the device target is rejected, omit `CAPY_DEVICE_ID` (runs on a cloud machine — needs a Lite plan or balance).
6. **Lock it down:** set `ALLOWED_TELEGRAM_USER_ID` to your own Telegram numeric user id (message @userinfobot to get it) so nobody else can spend tokens through the bot.

### Build steps (about 1–2 hours)
1. Copy `kit/relay/` to a folder on your PC, e.g. `C:\Users\you\jarvis-relay\`.
2. Copy `.env.example` to `.env` and fill it in. Never commit `.env`; keep it on the PC only.
3. Install the single dependency: `pip install requests` (already present if requirements.txt is used).
4. Test in a terminal: `python relay.py`. Message the bot on Telegram: "hey". You should see the typing indicator, then a reply from Capy.
5. Test the study-partner path: send a photo of a math problem with the caption "Hint only, don't solve it for me." The relay uploads the photo and Capy replies with a hint.
6. Test `/new` (fresh thread) and `/status` (thread id and status).
7. Install autostart: run `install-task.ps1` in PowerShell (registers "Jarvis Relay" at logon). Reboot-test once.

### Cost model
- Telegram + relay: $0.
- Capy tokens: $0 on a connected Claude/Codex subscription or a free/BYOK key (no markup).
- Machine: $0 with the `device` target on your PC; otherwise cloud machine time bills credits ($0.40/hr for Large; use Small $0.10/hr if needed).

### Limits and honest caveats
- **Voice notes:** Telegram voice/audio can be attached as a file, but Capy is not guaranteed to transcribe audio reliably. Text and photos are the supported path; add a speech-to-text step later if wanted.
- **One turn at a time per chat:** the relay waits for a turn to settle before replying; long research tasks (minutes) will take that long. It sends a "working on it" typing indicator, and you can keep using the Capy app in parallel.
- **PC offline:** with a device target, turns wait until the PC reconnects; without one, they run in the cloud and cost machine minutes.
- **Free-with-ads cannot run here** — API turns require a connected model. That's the price of a real chat app; the Capy app browser route stays free.

---

---

## Chat surfaces: what is actually real for Jarvis

| Surface | How it works | Setup | Free-with-ads? | Gotchas |
|---|---|---|---|---|
| **Capy app in phone browser / iOS TestFlight** | Message the Jarvis Captain directly; push notifications via Settings → Notifications (iPhone: Add to Home Screen from Safari for web push) | Create Captain + project; open capy.ai on phone | **Yes** (web/desktop app turns) | No native Android app yet; iOS app is TestFlight; free versions show an ad above the composer and are No ZDR; device crew work waits if PC offline |
| **Slack DM or channel** | Install the Capy Slack app; link your Slack account; DM the app or `@Capy` in a channel; `@Capy captain=Jarvis <msg>` routes to the Captain; replies mirror to Slack | Settings → Integrations → Slack → Connect Slack → Link account; a Slack workspace where you can install apps | **No** — needs a connected Claude/Codex subscription or BYOK key | Mentions/DMs work on every Slack plan (AI assistant panel needs paid Slack); private Captain accepts `captain=` only from owner/added people; Slack-started turns fail on free-with-ads |
| **Telegram (custom relay)** | Included `kit/relay/relay.py` long-polls Telegram → Capy API thread → polls transcript → replies; photos uploaded as attachments | Bot token from @BotFather, Capy API key, connected model, optional device target | **No** — API turns need a connected model | PC must run the relay; one turn at a time; voice notes not reliably transcribed |
| **Discord (custom bot)** | No native integration and no Discord listing in the marketplace. Write a bot (discord.py gateway or Interactions endpoint) that calls the Capy API the same way the Telegram relay does | Discord bot token + Message Content intent; host the bot (PC or always-on host/Val Town/Cloudflare Worker) | **No** — API turns need a connected model | Receiving messages needs a gateway (WebSocket) or public HTTPS interactions endpoint; 3-second interaction ack if using slash commands; moderation/spam your problem |
| **iMessage / WhatsApp / SMS** | Marketplace plugin **Photon** ("Send and read messages across iMessage, WhatsApp, and SMS", OAuth) and **Twilio Developer Kit** give the agent send/read tools; inbound messages do not start Capy threads natively — pair with an incoming-webhook automation or a relay | Install plugin via Settings → MCP & plugins; OAuth; check Photon/Twilio pricing and terms (not documented in Capy docs) | Send/read tools work in any thread; inbound automation turns need a connected model | Not a native chat integration; inbound routing is custom; SMS/WhatsApp fees are third-party |
| **Capy org group chat (shared Captain)** | Invite friends to the Capy org (unlimited members on every plan), share a Captain with them, and everyone messages it in one group chat with reactions/replies | Settings → Members invite; Captain Sharing → Everyone at org or Only specific people (needs Private work on) | **Likely** for app-messaged turns, not explicitly documented for other members — test | Captain acts as its owner (you): friends' usage runs on your connections/credits; every member can read every shared thread in shared projects unless you use private projects/Captain; friends need Capy accounts |

**Slack DMs to @Capy, exactly:** any org member can install the Slack app from Settings → Integrations → Slack; it applies to the whole Capy org; you link your personal Slack account so threads you start belong to you. DMs and channel mentions without an explicit mapping go to the **default project**. `@Capy captain=Jarvis ...` (in a channel or a DM) sends the message to that Captain instead of starting a new thread; if the Captain is private, only its owner and people added by the owner can use `captain=`; Capy replies with a button to open the Captain. Slack-started threads cannot use free-with-ads models, so connect a subscription or BYOK key first.

---

## Build 2 — Group-chat bot for friends

**Goal:** one shared chat where friends can talk to a bot (study help, trip planning, fantasy league stats, club admin) with a personality and memory.

### Option A — Shared Captain inside your Capy org (fastest, no code)
- **Components:** Capy org members + one shared Captain (e.g., "Study Group") + Captain Drive (rules, memory files, skills) + crew threads if needed.
- **Setup steps:**
  1. Settings → Org → General: turn on **Private work** if you want a private Captain shared with named friends only.
  2. Settings → Members: invite friends by email (unlimited members, no per-seat cost).
  3. Create a Captain for the group (project required), write its `AGENTS.md` (persona, rules, "no homework answers without trying") and `CREW.md`.
  4. Captain Settings → Sharing: **Only specific people** (the friends) or Everyone at your organization.
  5. Friends open capy.ai (or the mobile app) and message the Captain in its group chat.
- **Free vs paid:** $0 with free-with-ads models if friends message from the app (test this — docs only promise free versions "while you message the Captain or the thread from the app"); Captain runs as **your** owner identity, so any credits/connections used are yours. Cloud crew threads bill machine time; set the Captain's machine to a device or keep crew work light.
- **What breaks / awkward:** friends need Capy accounts; they can see the Captain's crew/Drive; every org member can read shared project threads unless everything is private; one friend spamming messages can trigger crew threads and spend your credits — put "ask before starting crew threads, never spend credits" in `AGENTS.md` and check Captain Limits (Budget, Machines, Models).
- **Effort:** 20–30 minutes. Best for a small trusted group (study group, club officers).

### Option B — Slack workspace with the native Capy app
- **Components:** Slack workspace (free plan is fine for mentions/DMs) + Capy Slack app installed on the org + a shared Captain (`@Capy captain=<name>`) or default-project threads + connected model.
- **Setup steps:** create a free Slack workspace for friends (or use an existing one where you're allowed to install apps) → Settings → Integrations → Slack → Connect Slack → link account → invite friends to the Slack channel → they `@Capy` or DM the app; use `captain=<name>` to route to the group's Captain; `aside ...` keeps chatter out of the agent's context; `mute`/`stop`/`archive` control threads.
- **Free vs paid:** Slack itself free for mentions/DMs; Capy needs a connected Claude/Codex subscription or BYOK key (free-with-ads can't run Slack turns); cloud machine minutes apply to threads unless a Captain's machine is a device. Slack's free-plan history limits are Slack's rules, not Capy's.
- **What breaks / awkward:** the Slack app connection is org-wide; Slack's AI assistant panel needs a paid Slack plan; multiple Slack workspaces per Capy org are **not documented**; bots reach only shared Captains; Slack threads are cloud-side, so plan/credits or a device-machine Captain are needed.
- **Effort:** 30–45 minutes.

### Option C — Telegram group bot (adapt the included relay)
- **Components:** Telegram group + bot from @BotFather + a modified `relay.py` (map the group chat id to one Capy thread; strip `@botname` mentions; ignore other bots; optional per-user threads) + connected model + device target.
- **Setup steps:** create bot, turn off privacy mode in BotFather (`/setprivacy` → Disable) or only respond to `/ask@bot` commands, add the bot to the group, extend `handle_message` to use `chat_id` (group id) as the key and post replies to the group; lock to allowed user ids or rate-limit per user.
- **Free vs paid:** $0 tokens on a connected subscription/free BYOK key + device target; PC must be on; Telegram is free.
- **What breaks / awkward:** group members can trigger unlimited turns on your key — add per-user allowlist/rate limit; bot sees all group messages if privacy mode is off (privacy concern); one shared thread context for the whole group unless you map per-user threads.
- **Effort:** 2–4 hours (relay is already tested; group handling and rate limiting are the new work).

### Option D — Discord bot (custom code)
- **Components:** Discord application + bot token + Message Content intent + a Python bot (discord.py) that forwards mentions/DMs to the Capy API and posts replies back; host on your PC or an always-on worker (Val Town/Cloudflare) if it must run when the PC sleeps.
- **Setup steps:** create app in Discord Developer Portal → Bot → copy token → enable Message Content intent → invite bot to server → map channel/server to a Capy thread → rate limit and ignore bots.
- **Free vs paid:** Discord free; Capy needs connected model + (for $0) device target; always-on hosting may need a host that runs when the PC is off.
- **What breaks / awkward:** no native integration or marketplace plugin found; Discord's gateway needs a persistent process (not long polling via simple HTTP); slash-command interactions need a public HTTPS endpoint and a 3-second ack; more moving parts than Telegram.
- **Effort:** 3–5 hours for a reliable bot.

### Option E — iMessage / WhatsApp via Photon or Twilio MCP
- **Components:** Photon or Twilio plugin/MCP server + (for inbound) an incoming-webhook automation or relay.
- **Setup steps:** install the plugin (Settings → MCP & plugins), authorize, test send/read; for inbound, point the service's webhook at a Capy automation incoming-webhook URL (needs project + connected model) or a small relay.
- **Free vs paid:** Capy side is BYOK/credits for automations; Photon/Twilio pricing and terms are third-party and not documented in Capy docs — check before committing.
- **What breaks / awkward:** outbound is easy; inbound message → thread → reply back to the chat is not native and needs custom glue; SMS/WhatsApp fees; iMessage requires a Mac or Photon's service.
- **Effort:** 1–2 hours to send/read; 3+ hours for two-way group chat.

**Recommendation:** Option A for a small trusted group of friends in Capy (free, 20 min), Option B if the group already lives in Slack, Option C if they live in Telegram and you don't mind running the relay.

---

## Build 3 — Scheduled daily briefing / life-admin automation

**Goal:** a morning brief (today's classes, deadlines, calendar, SAT block, one pipeline task) and a Sunday weekly review that arrive without you asking.

### What can trigger a scheduled run

| Mechanism | Trigger | Project needed? | Model | Machine / wake behavior | Best for |
|---|---|---|---|---|---|
| **Capy automation — schedule** | Cron in an IANA timezone (5-min floor; optional exact time; first run starts up to 5 min late unless exact time) | **Yes** | Connected subscription/BYOK or credits — **free-with-ads cannot run** | Normal thread with a machine; cloud machine bills while awake; device targeting **not documented** | The clean native route once a Lite plan/balance and a connected model exist |
| **Capy automation — incoming webhook** | HTTP POST to a per-automation secret URL (one per automation; filters/regex; AI triage; body ≤256 KB) | **Yes** | Same as above | Same as above | Letting a script, phone shortcut, or other service start the briefing |
| **Capy automation — Slack / GitHub / on-demand** | Slack message in a channel (optional burst grouping), GitHub events, manual run | **Yes** | Same as above | Same as above | "Brief me" via a Slack message; PR/CI follow-ups |
| **In-thread timer** | Agent sets a timer up to 7 days out while chatting | No | Free-with-ads in an app-messaged thread is **not explicitly documented** for timer-started turns — test | Cloud thread wakes for the timer (billing while awake); device thread only wakes while PC is online (waits up to 24 h) | "Remind me tomorrow at 7" without any plan |
| **Windows Task Scheduler on your PC + Telegram relay** | Local cron/scheduled task sends a Telegram message to the bot (or a small script calls the API) | No (API `device` target) | Connected subscription/BYOK key | PC must be on at trigger time; no cloud machine cost | $0 daily brief with a real phone notification |
| **Phone alarm → Capy app** | Manual message "morning brief" | No | Free-with-ads (app-messaged) | Device crew work needs PC online | Zero setup, not automatic |

### Project scoping, and what wakes a thread on your PC vs the cloud
- **Automations belong to one project.** A Captain must also belong to a project, and its crew threads must be in that project. If you already have a Captain with no project, move it into a project (or create an **Opportunities**/**Jarvis** project) before expecting crew threads or automations to work with it. A Captain with no project is not documented to run crew work or automations.
- **What wakes a thread:** a message from a person (app, Slack, Linear, API, `@capy` on a PR), CI results, reviews/comments, a merge/conflict, a subagent or another agent, or something the agent set up (timer ≤7 days, background command, watch on GitHub/Slack/webhook ≤30 days).
- **Cloud thread:** wakes on all of those events; bills machine time while awake; a timer or detached process does not keep it awake, but a background command does (up to 6 h); sleeping machine keeps its disk, loses running processes.
- **Device thread (your PC):** wakes while the desktop app is running and the PC is online; if the PC is asleep/offline it holds the event and resumes on reconnect, up to 24 h. No machine-time charge. Desktop computer control is `none`, but bash/files/browser work.
- **Automation runs:** docs describe every run as a normal thread with a machine and never mention choosing a device for an automation — treat "automation on my PC" as **not documented** and test before relying on it. Free-with-ads models fail in automation turns, so an automation needs a connected model and (unless a device target works) a Lite plan/balance for cloud machine minutes.

### Route 1 — Native automation (recommended once a plan + connected model exist)
- **Components:** a project (e.g., **Jarvis**), one automation with a schedule trigger (`0 6 * * 1-5`, timezone `America/Los_Angeles`), `thread_mode: "single"` so the briefing thread keeps context, `max_runs_per_day: 1`, optional service-user run-as principal for long-lived jobs, the Captain/Drive memory files, and optionally Google Workspace MCP (Gmail/Calendar/Tasks) so the brief pulls real events.
- **Setup steps:**
  1. Create the project and move the Jarvis Captain (or a "Briefing" Captain) into it.
  2. Connect a model (Claude/Codex subscription or Google/OpenRouter key) or add balance.
  3. Create the automation (Automations page or ask Capy in a thread):
     - Name: `Morning brief`
     - Schedule: `0 6 * * 1-5`, timezone `America/Los_Angeles`
     - Thread mode: `single`
     - Prompt: "You are Jarvis. Read profile.md, deadlines.md, sat/plan.md, and pipeline/opportunities.csv in the Captain's Drive. If Google Calendar/Tasks are connected, pull today's events and open tasks. Write a 150-word morning brief: today's classes and events, anything due in the next 7 days, today's SAT block from sat/plan.md, and one pipeline/money task. Put it in the briefing thread. Do not start crew threads unless something is due within 48 hours."
  4. Add a second automation for the Sunday review: `0 18 * * 0`, `single` mode, prompt "Run skills/weekly-review".
  5. Use **Run now** to test; check **Events** for the run history.
- **Free vs paid:** Lite $20/month ($1 first 7 days) gives 30,000 machine minutes and $20 model usage; Pro $100/month gives 150,000 minutes. With a connected BYOK key/subscription, tokens are free but cloud machine time still needs plan/balance. On a Small machine ($0.10/hr = 1 machine minute per minute), a 10-minute daily run is ~5 hours/month (~300 machine minutes) — well inside Lite; the real cost is the plan if you don't otherwise need one.
- **What breaks / awkward:** no free-with-ads; project required; first run can start up to 5 minutes late unless Exact time is on; missed occurrences coalesce; `max_runs_per_day` skips are visible as skipped runs; the automation runs as you (or a service user), not as a teammate.
- **Effort:** 20–30 minutes after the plan/model are connected.

### Route 2 — $0 briefing with Telegram relay + Windows Task Scheduler
- **Components:** `kit/relay/relay.py` configured with a device target + a connected subscription/free BYOK key. Its `--brief` mode sends a prompt into the mapped Capy thread, waits for the reply, and posts the answer to the Telegram chat (a bot cannot trigger itself through Telegram, so `--brief` calls Capy directly and reuses the relay's thread mapping).
- **Setup steps:** finish Playbook 1 Tier 1 and message the bot once so `state.json` has a chat (or set `TELEGRAM_CHAT_ID`) → test `python relay.py --brief` → register Windows Task Scheduler: `schtasks /Create /SC WEEKLY /D MON,TUE,WED,THU,FRI /ST 06:30 /TN "Jarvis Morning Brief" /TR "\"C:\Users\you\AppData\Local\Programs\Python\Python312\pythonw.exe\" \"C:\Users\you\jarvis-relay\relay.py\" --brief"` (use your real `pythonw.exe` path from `where pythonw`, and your relay folder) → test with `schtasks /Run /TN "Jarvis Morning Brief"`.
- **Free vs paid:** $0 tokens on a connected subscription/free BYOK key; $0 machine (device target); Telegram free; PC must be on at 6:30am (if it's asleep, the brief arrives when it wakes and the task runs late or on next logon if StartWhenAvailable is set).
- **What breaks / awkward:** relies on the PC being awake; the relay does not need to be running for `--brief` (it runs standalone), but the desktop app does for the device target; one turn at a time; no Google Calendar unless MCP is connected; the default prompt is in `relay.py` (`DEFAULT_BRIEF_PROMPT`) or pass custom text after `--brief`.
- **Effort:** 1–2 hours on top of Tier 1.

### Route 3 — No-plan in-thread timer
- Ask Jarvis in the Capy app: "Brief me tomorrow at 7am: read deadlines.md and sat/plan.md, then send my 150-word plan in this thread." The agent can set a timer up to 7 days out. Works today with no automation; whether a timer-started turn can use free-with-ads models is not explicitly documented (the thread was app-messaged, so likely — test it); a device crew thread waits if the PC is asleep. Repeat the request weekly, or chain timers.
- **Effort:** 2 minutes; least reliable as an alarm clock.

### Briefing prompt template (use in any route)
```text
You are Jarvis. Read profile.md, deadlines.md, sat/plan.md, and pipeline/opportunities.csv in the Captain's Drive.
If Google Calendar and Tasks are connected, pull today's events and open tasks.
Write a 150-word morning brief:
1. Today's classes, events, and hard deadlines (anything within 7 days first).
2. Today's SAT block from sat/plan.md (skill + 25-30 min task).
3. One pipeline/money next action with its due date.
4. One question I should answer today.
Keep it under 150 words, no filler. Save a 2-line summary to memory/log.md. Do not start crew threads unless something is due within 48 hours.
```

## The study/homework partner (both tiers)

Jarvis behaves like a good tutor, not an answer machine, because `AGENTS.md` and the `homework-partner` / `sat-coach` skills say so:

- **Default Socratic mode.** Ask for the student's attempt first; give a hint ladder (nudge → method → worked step); only show the full solution when the student says "show full solution" or after two failed attempts.
- **Photo-first.** The student can snap a worksheet or textbook page; Jarvis transcribes the problem back to confirm it read it correctly, then helps.
- **One follow-up question.** After any solved problem, Jarvis gives one similar practice question to confirm understanding.
- **Weak-spot log.** Recurring mistakes go to `sat/error-log.csv` or `school/weak-spots.md` so review targets what the student actually misses.
- **Quiz mode.** "Quiz me" → one question at a time, waits for the student's answer, explains the trap, moves on; logs misses.
- **Never just writes the essay.** For school essays, Jarvis brainstorms, outlines, critiques, and checks grammar — it does not fabricate stories or write in a voice that isn't the student's; placeholders are marked `[YOUR DETAIL]`.
- **End-of-session memory.** "Log this session" appends a 3-line summary to `memory/log.md`, so tomorrow's Jarvis knows what happened.

## Files used by this playbook
- `kit/captain/AGENTS.md`, `kit/captain/CREW.md`
- `kit/drive/profile.md`
- `kit/drive/skills/*/SKILL.md`
- `kit/drive/` seed files (`deadlines.md`, `memory/log.md`, `sat/`, `pipeline/`)
- `kit/relay/*` (relay.py, .env.example, requirements.txt, run_jarvis.bat, install-task.ps1, README.md)

## The three Jarvis builds at a glance
- **Build 1 — personal Jarvis on your phone + study/homework partner:** Tier 0 Capy-native Jarvis Captain (20–30 min, $0) and Tier 1 Telegram relay (1–2 hrs, connected model needed).
- **Build 2 — group-chat bot for friends:** shared Captain in your Capy org (20–30 min, $0 if free models apply to members' app turns), Slack workspace with @Capy (30–45 min, connected model), Telegram group via adapted relay (2–4 hrs), Discord custom bot (3–5 hrs), iMessage/WhatsApp via Photon/Twilio MCP (1–2 hrs send/read, 3+ hrs two-way).
- **Build 3 — scheduled daily briefing / life-admin:** native Capy automation (20–30 min, needs project + connected model + Lite plan/balance), $0 Telegram relay + Windows Task Scheduler (1–2 hrs), or an in-thread timer (2 min, least reliable).
