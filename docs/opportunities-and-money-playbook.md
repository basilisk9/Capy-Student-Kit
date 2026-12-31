# Playbook 3 — Scholarships, internships, college research, and making money

*Part of **capy-student-kit**. Capy details were checked against [docs.capy.ai](https://docs.capy.ai) in December 2026 — re-check the docs before relying on a specific limit or price. Deadlines, eligibility, and prices change: always verify them on the official page and note the date checked. Examples use Cupertino / San Jose / California and Monta Vista HS / FUHSD — replace them with your own area and school.*

**Goal:** a standing pipeline that (a) finds and verifies real opportunities for a high-school junior who codes, (b) turns each good one into a submitted application with minimal friction, and (c) creates a paid side income from skills you already have — all tracked in one place and run by a Captain from your phone.

**If you already have a Captain for this** (for example, one created without a project): move it into a project (a new **Opportunities** project, or **Jarvis**), give it the `scholarship-scout`, `internship-scout`, `cold-email`, `essay-editor`, and `weekly-review` skills, and seed the pipeline files below. Or create one "Opportunities" Captain that owns all four lanes — fewer places to check.

---

## The pipeline (one Drive folder, four lanes)

Seed these in the Captain's Drive from `kit/drive/pipeline/`:

1. **`brag-sheet.md`** — the single source of truth every essay, email, and application draws from:
   - academics: school, city/state, class year, GPA (weighted/unweighted), courses, AP/SAT/PSAT scores, awards
   - activities: clubs, leadership, sports, volunteering, jobs, projects (with numbers and links)
   - coding portfolio: GitHub repos, live demos, hackathons, what you built and what it did
   - story bank: 5–8 specific anecdotes with concrete details (a bug you fixed, a person you helped, a thing you shipped)
   - eligibility facts: state, grade, citizenship status, household info for need-based aid (keep the detailed financial numbers out of free-with-ads threads)
   - essay bank: personal statement, "why me", activity descriptions, reusable 150-word bio
2. **`opportunities.csv`** — the tracker:
   `id,type,name,org,amount_or_pay,eligibility,deadline,link,fit_score,effort,status,next_action,next_action_date,notes,source_checked_date`
   - `type`: scholarship / internship / summer_program / research / job / gig / college / contest
   - `status`: found → qualified → drafting → submitted → interview → offer → result / rejected / skipped
3. **`money-offers.md`** — productized services, pricing, outreach scripts, and client tracker (see the Money section).
4. **`college-list.md`** — target / likely / safety schools with deadlines, testing policy, merit-aid notes, CS program notes, visit/fly-in info.

---

## Lane 1 — Scholarships (weekly discovery + applications)

### Weekly discovery sweep (Monday, 15–20 minutes)
Prompt to the Captain from the phone (it spawns crew threads/subagents):
> Run my weekly scholarship sweep. Read pipeline/brag-sheet.md for eligibility and pipeline/opportunities.csv to avoid duplicates. Search for scholarships open to a high-school junior in [YOUR STATE] (Class of [YEAR]), including national, local, company-sponsored, and coding/STEM awards. Verify every deadline and eligibility claim on the official page; skip anything with an application fee or "guaranteed" language. Add qualified new ones to opportunities.csv with fit score (1–5), effort (S/M/L), deadline, link, and date checked. Report the top 5 by fit ÷ effort, under 200 words.

What Capy does well here: parallel search across many sources, fetching official pages to confirm deadlines and eligibility, deduplicating against the tracker, flagging scams, and tailoring to the student's profile (GPA, coding projects, location, grade). What you must do: confirm the final list and decide what to apply to.

### Application loop (per chosen scholarship)
1. Crew thread per application: "Draft the [name] application using brag-sheet.md and the prompt at [link]. Outline first, then draft. Mark anything you don't know as [YOUR DETAIL]."
2. You add the real details; `essay-editor` critiques for specificity, voice, and answering the actual prompt.
3. Short answers and activity lists come from the brag sheet; never fabricate an award or a number.
4. If the application is an online form, the browser tool can fill fields with you watching; **you click submit** (guardrail in `AGENTS.md`/`CREW.md`).
5. Update `opportunities.csv`: status → submitted, next_action → "follow up on result date".

---

## Lane 2 — Internships, summer programs, and research

Weekly sweep prompt:
> Run my weekly internship and program sweep for a high-school junior who codes (Python, web, AI tools). Cover: summer research programs at universities, paid internships at local startups/companies that accept high-schoolers, AI/coding fellowships and hackathons with prizes, and paid freelance gigs. Check age/eligibility on each official page, verify the company or lab is real (real domain, real people), and add qualified rows to opportunities.csv with a cold-email angle for each. Report top 5, under 200 words.

Then the outreach loop:
- **Target list:** 20–30 companies/labs/professors — small enough to personalize, local enough to meet.
- **Cold email** (`cold-email` skill): 120–150 words, one specific hook about their product/lab, one concrete thing you can do (a demo, a repo, a small automation), a clear ask (15-minute call, a trial project, an unpaid shadow day). Draft only; you send from your own email.
- **Follow-up cadence:** day 5 and day 12, short bump; log every touch in `opportunities.csv`.
- **Interview prep:** crew thread plays interviewer for behavioral + technical questions, records feedback in the tracker.
- **Age reality:** many platforms (Upwork, Fiverr, most formal internships) require 18+ or parental consent — the sweep must flag age rules, and local/neighborhood work or research labs with parental permission are the realistic lanes.

---

## Lane 3 — College research (light, monthly, deeper in junior spring)

Prompt:
> Build/refresh college-list.md for a CS-focused high-school junior: 6 targets, 6 likelies, 3 safeties (including in-state public options and out-of-state merit possibilities). For each: deadlines, testing policy, CS program notes, merit aid, cost estimate, and one thing I should do this month. Cite official pages and date checked. Flag any fly-in or pre-college summer program I'm eligible for.

Capy can build a comparison page with the `make-a-page` skill and keep deadlines synced to Google Calendar/Tasks via the MCP servers. You make the final list. School-specific counseling and district tools are worth mapping separately — for example, a school like Monta Vista HS in California's FUHSD district uses Schoology (LMS), Infinite Campus (grades and transcript), and Naviance (college).

---

## Lane 4 — Making money (productize one skill, then let Capy run the back office)

Pick **one** offer and validate it with 10 conversations before building anything big. Three realistic options for a coding high-schooler in a tech-heavy suburb (examples below use Cupertino / San Jose, CA — swap in your area):

| Offer | Who pays | Typical price | Why it fits |
|---|---|---|---|
| Small-business website + Google Business Profile cleanup | Local shops, tutors, salons, contractors with weak or no sites | $300–800 one-time + $25–50/mo hosting/updates | Fast to deliver with Capy building; visible before/after |
| Automation for a local business (booking form → email/Sheet, review requests, simple chatbot) | Same local businesses | $150–500 setup | Uses Capy API/automations; recurring maintenance |
| SAT/AP math tutoring for middle/high schoolers | Neighbors, family friends, Nextdoor, school clubs | $25–40/hr | You're studying for the SAT anyway; zero delivery risk |

How Capy runs the back office:
- **Offer + pricing:** `money-offers.md` with the exact package, price, what's included, turnaround, and a one-page proposal template.
- **Leads:** weekly subagent sweep of local businesses in your area (e.g., Cupertino / San Jose, CA) with no website or a broken mobile site; output rows with business name, owner contact if public, what's missing, and a personalized 3-line pitch.
- **Outreach:** `cold-email` skill for email/Instagram DM scripts; parent-approved in-person script for walk-ins.
- **Delivery:** a crew thread builds the site/automation (Capy codes, so this is the one place where the coding strength is the product); you review in the browser and ship.
- **Admin:** invoice template, simple contract, client tracker (`status, paid?, deliverables, renewal date`), and a monthly "who owes me / what's due" review.
- **Payment reality:** as a minor, use a parent's Zelle/Venmo/bank for receiving money and check platform age rules (Upwork/Fiverr are 18+; local clients and tutoring are fine with parent involvement).

Weekly money prompt:
> Run my money review: read money-offers.md and opportunities.csv (type=gig/job). List leads to follow up, proposals to send, work due, and money owed. Draft the next 5 outreach messages. Don't send anything.

---

## Weekly cadence (15 minutes a day, 45 on Sunday)

| Day | Action |
|---|---|
| Monday | Scholarship + internship sweep (one prompt, Captain spawns crew threads) |
| Tuesday | Application drafting thread (one scholarship or one internship email) |
| Wednesday | Money lane: 5 outreach drafts, follow-ups, client work |
| Thursday | College research or essay editing |
| Friday | Deadline check: anything due in the next 14 days → Calendar/Tasks + `deadlines.md` |
| Sunday | Weekly review: pipeline counts, wins, what's stuck, next week's 3 priorities |

**Sunday review prompt:**
> Weekly review: read pipeline/opportunities.csv, deadlines.md, and money-offers.md. Report what moved, what's due in 14 days, what's stuck, and my 3 priorities for next week. Update trackers.

---

## Scheduling and cost

- **Zero-cost:** message the Captain from the phone browser (free-with-ads models) and do the weekly prompts manually; use Google Tasks/Calendar MCP for reminders.
- **Telegram relay:** push the Monday sweep or Friday deadline check from a Windows scheduled task through the relay.
- **Capy automations (needs project + plan/credits + connected model):** Monday 07:00 sweep in `single` thread mode, Friday 16:00 deadline check, Sunday 18:00 weekly review, with `max_runs_per_day: 1`. AI triage is free, but the run itself is a normal thread with a machine and cannot use free-with-ads models.

## Guardrails
- Never submit an application, send an email/DM, sign a contract, or pay a fee without your explicit "send it"/"submit it" in that conversation.
- Cite every deadline/eligibility claim with the official URL and date checked; if a page can't be verified, mark it "unverified" and don't rely on it.
- Never pay to apply to a scholarship; flag anything asking for SSN, bank details, or a fee as a scam risk.
- Financial-aid documents (tax returns, SSNs) stay out of free-with-ads threads — use a connected subscription model thread and keep documents in a private folder, not chat.
- Essays must be your stories and voice; Capy outlines, drafts from your notes, and critiques — it does not invent experiences.

## Verification checklist
- [ ] `brag-sheet.md` is complete enough that a draft essay needs only `[YOUR DETAIL]` fill-ins.
- [ ] `opportunities.csv` has ≥ 10 verified rows after two weekly sweeps, each with a link and date checked.
- [ ] One application goes from sweep → draft → your edit → submitted → tracker updated.
- [ ] One cold email is drafted, reviewed, sent by you, and followed up on day 5 and day 12.
- [ ] `money-offers.md` has one offer with a price and a proposal template, plus 5 drafted outreach messages.

## Files used by this playbook
- `kit/drive/skills/scholarship-scout/SKILL.md`, `internship-scout/SKILL.md`, `cold-email/SKILL.md`, `essay-editor/SKILL.md`, `weekly-review/SKILL.md`
- `kit/drive/pipeline/brag-sheet.md`, `opportunities.csv`, `money-offers.md`, `college-list.md`
