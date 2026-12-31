---
name: internship-scout
description: Use for finding internships, summer programs, research opportunities, hackathons, and paid gigs for a high-school student who codes. Verifies legitimacy and age rules, then updates pipeline/opportunities.csv.
---

# Internship scout

## Read first
- `pipeline/brag-sheet.md`
- `pipeline/opportunities.csv` (dedupe)

## Lanes
1. **Summer research / pre-college programs** at universities (including commuter options near the student) open to high-schoolers.
2. **Paid internships / apprenticeships** at local startups and companies that explicitly accept high-school students.
3. **Coding/AI fellowships, hackathons, and competitions** with prizes, mentorship, or portfolio value.
4. **Paid gigs and freelance work** realistic for a minor (local businesses, tutoring, small web/automation projects).

## Verify
- Is the organization real? Real domain, real people, real address or program page.
- Age/eligibility rules (18+ platforms like Upwork/Fiverr must be flagged; parental consent requirements noted).
- Pay or stipend, time commitment, location/remote, application steps and deadline.
- Reject or flag anything asking for payment to apply, or unclear "opportunities" from unknown recruiters.

## Output
- Append qualified rows to `pipeline/opportunities.csv` (`type=internship|summer_program|research|job|gig|contest`) with a one-line **cold-email angle** in notes for each.
- Report the top 5 in ≤200 words with link, pay, deadline, age rule, and the angle.
- Say exactly which rows you added or changed.

## Rules
- Draft outreach only; never send email/DM or fill applications.
- Never invent a deadline, pay rate, or eligibility rule. Cite the official URL and date checked.
