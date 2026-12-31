# The kit — where each file goes

Three folders, three destinations:

| Folder | Destination | How |
|---|---|---|
| `captain/` | The Captain's **Instructions** pane (Captain settings → Instructions) | Paste `AGENTS.md` and `CREW.md` as-is |
| `drive/` | The Captain's **Drive** (root) | Copy the contents of `drive/` into the Captain's Drive root, keeping the same paths |
| `relay/` | A folder on your PC (optional) | The Telegram bridge. It is not part of the Drive — see [`relay/README.md`](relay/README.md) |

After copying, the Captain's Drive should look like this:

```text
profile.md
deadlines.md
memory/log.md
sat/plan.md
sat/error-log.csv
sat/progress.md
pipeline/brag-sheet.md
pipeline/opportunities.csv
pipeline/money-offers.md
pipeline/college-list.md
skills/cold-email/SKILL.md
skills/essay-editor/SKILL.md
skills/homework-partner/SKILL.md
skills/internship-scout/SKILL.md
skills/sat-coach/SKILL.md
skills/scholarship-scout/SKILL.md
skills/weekly-review/SKILL.md
```

Everything in `drive/` is a seed: fill in `profile.md` first (it is what makes every answer personal), then edit the rest freely and let Jarvis keep it current. Anything written as `[YOUR ...]` or `[ ]` is a placeholder for you to replace.

The full build guide, including the optional Telegram relay, group-chat bots, and scheduled briefings, is in [`../docs/jarvis-build-playbook.md`](../docs/jarvis-build-playbook.md).
