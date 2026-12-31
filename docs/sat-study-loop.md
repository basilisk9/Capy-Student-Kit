# Playbook 2 — SAT study loop: turn practice into a tracked error log

*Part of **capy-student-kit**. Capy details were checked against [docs.capy.ai](https://docs.capy.ai) in December 2026 — re-check the docs before relying on a specific limit or price. SAT dates and registration deadlines change: always verify them on College Board.*

**Goal:** a repeatable daily loop (25–40 minutes) where every practice question either confirms a skill or becomes a logged error with a root cause, and the next day's drill targets exactly those weak spots. Capy is the coach, grader, question generator, and record-keeper; you do the actual practice.

**Why Capy is good at this:** it reads photos of missed questions, explains the trap, generates fresh "clone" questions on demand, keeps a CSV error log and progress history in Drive across threads, and quizzes you one question at a time from the phone. It is not a proctored test or an official score — official practice tests (College Board Bluebook) and Khan Academy remain the source of real questions and real score estimates.

---

## What to set up (once, ~15 minutes)

Use the Jarvis Captain from Playbook 1 (or a dedicated "Study" Captain in the same project) and its `sat-coach` skill. Seed three files in the Captain's Drive under `sat/` (seed files in `kit/drive/sat/`):

1. **`sat/plan.md`** — test date(s), registration deadline, target score, baseline (date, total, Math, Reading & Writing), weekly time budget (e.g., 30 min × 5 days + one 60–90 min timed block), and the skill list:
   - Math: Algebra · Advanced Math · Problem-Solving & Data Analysis · Geometry & Trigonometry
   - Reading & Writing: Information & Ideas · Craft & Structure · Expression of Ideas · Standard English Conventions
2. **`sat/error-log.csv`** — one row per miss:
   `date,section,skill,source,question_summary,my_answer,correct_answer,root_cause,rule_to_remember,recheck_date`
   Root causes stay a short fixed list so patterns show up: *concept gap, careless/misread, time pressure, trap answer, guessing*.
3. **`sat/progress.md`** — one block per practice test or timed section: date, source, raw score, scaled estimate, per-skill misses, what changed, next focus.

Also put a one-line rule in the Captain's `AGENTS.md`: "For SAT work, always follow skills/sat-coach and update the three files in `sat/` before the session ends."

---

## The daily loop (25–40 minutes)

| Step | Time | What happens | Who does it |
|---|---|---|---|
| 1. Warm-up from old errors | 5 min | Jarvis picks 3 questions from skills with errors due for re-test (`recheck_date` today), asks them one at a time | Jarvis asks, you answer |
| 2. Focus block | 15–20 min | 5–8 questions on the week's weakest skill — do them in Bluebook/Khan Academy or on paper; send answers (or photos of work) to Jarvis | You practice, Jarvis grades |
| 3. Error log | 5 min | For every miss, Jarvis asks "what happened?" and writes the row with root cause and a one-line rule | Jarvis writes `sat/error-log.csv` |
| 4. Clone check | 5 min | Jarvis writes 2 original questions on the same rule; you answer to prove the fix | Jarvis generates, grades |
| 5. Close-out | 2 min | Jarvis updates `sat/progress.md` and `memory/log.md`, sets tomorrow's focus and `recheck_date`s | Jarvis |

**Prompt to start a session from the phone:**
> Run my SAT session for today. Read sat/plan.md, sat/error-log.csv, and sat/progress.md. Pick my weakest skill from the last 7 days, start with 3 due re-tests one at a time, then give me the focus block. Wait for my answer each time.

**Prompt for a photo of a missed question:**
> This is a question I missed on a timed section. Transcribe it, tell me the trap, ask me what I did wrong, then log it in sat/error-log.csv with root cause and a rule. Then give me one similar question.

---

## Weekly rhythm

- **Monday–Friday:** one daily loop (25–30 min) per day. If a day is skipped, Jarvis does not pile it up; it just re-tests due items.
- **Saturday (60–90 min):** a timed section (alternate Math and Reading & Writing) using official practice material. Afterward, Jarvis logs every miss, classifies root causes, and updates the score estimate.
- **Sunday (10 min):** Jarvis runs a progress review: error counts by skill, root-cause mix (concept vs careless vs time), trend, and the next week's one focus skill + two maintenance skills. Ask for a one-page visual progress report (`make-a-page` skill) once a month.

**Weekly review prompt:**
> Weekly SAT review: count errors by skill and root cause from sat/error-log.csv, update sat/progress.md, pick next week's focus skill, and give me a 5-day plan under 30 minutes a day.

---

## Spaced re-testing (what makes it stick)

- Every error row gets `recheck_date`: **+1 day** for careless/time errors, **+3 days** for concept gaps, **+7 days** for anything missed twice.
- Jarvis starts each session with due re-tests; a passed re-test gets a note in `sat/progress.md` (not deleted — patterns matter), a failed one moves to **+1 day** and bumps the skill's priority.
- A skill graduates from "focus" to "maintenance" after 3 consecutive correct answers on different days.

---

## How to run the schedule at $0

- **Free-with-ads + Capy app:** message Jarvis from the phone browser during study time; the ad above the composer keeps it free. Works today with no plan.
- **Phone reminder (manual):** a daily alarm labeled "Jarvis SAT 25" → open capy.ai → paste the session prompt. Zero setup.
- **Telegram relay push (if Tier 1 is built):** add a `--push` mode or a Windows Task Scheduler job that sends the bot "Prepare today's SAT session and send the first question" at 4pm weekdays; the relay forwards Jarvis's reply to Telegram. Still $0 with a connected key/subscription and device target.
- **Capy automation (needs a project + plan/credits):** weekday 16:00 schedule, `single` thread mode, prompt: "Build today's SAT session in the SAT thread: due re-tests first, then the focus block; update sat/progress.md after." Free-with-ads models cannot run automations, so this needs a connected model and cloud machine minutes.

---

## Guardrails (put in the Captain's `AGENTS.md` / `CREW.md`)

- Never invent an official score, test date, or registration deadline — quote the source URL and date checked (official dates come from College Board).
- Generate original practice questions for drills and clones; do not copy full official tests into Drive. Official practice stays in Bluebook/Khan Academy.
- Grade strictly: no partial credit for "almost right" on multiple choice; always show why the tempting wrong answer is wrong.
- Keep replies short on the phone: one question per message, no lecture before you answer.
- Log every miss before the session ends; an unlogged session didn't happen.

---

## Verification checklist
- [ ] `sat/plan.md` has test date, target, baseline, and skill list.
- [ ] One full session runs from the phone: 3 re-tests → focus block → 2 clones → files updated.
- [ ] `sat/error-log.csv` has at least 5 rows with root causes after week one.
- [ ] Sunday review produces a focus skill and a 5-day plan.
- [ ] Jarvis refuses to guess a test date without a source.

## Realistic expectations
- Capy-generated questions are good for targeted drill and clones, not for predicting an official score. Use official full-length practice tests for score estimates and update `sat/progress.md` with those results.
- Expect 6–10 weeks of consistent daily loops before error-log trends are meaningful.
- The loop is only as good as the honesty of the error log — "careless" should mean you truly knew it and misread; otherwise it's a concept gap.

## Files used by this playbook
- `kit/drive/skills/sat-coach/SKILL.md`
- `kit/drive/sat/plan.md`, `error-log.csv`, `progress.md`
