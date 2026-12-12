# Orchestration

The work splits into independent pieces: dossiers, plan chapters, comps, reviews. When the host can run
subagents or remote agents, run those pieces in parallel and keep the decisions, the integration and the
report's words with one orchestrator. Without them, do the same pieces in the same order yourself.

## Waves

| Wave | Pieces | Model strength |
|---|---|---|
| Research | one agent per dossier; a separate price pass | strongest for domain and compliance; standard for the rest |
| Plan | the orchestrator writes decisions and the chapter brief; one agent per chapter | strongest for data, security and design-critical chapters |
| Plan review | completeness reviewer; consistency reviewer; then the chapter agents conform | strongest |
| Screens | a lead builds the shared look and the main screen; then one agent per area | strong design model |
| Report | the orchestrator writes the parts (one voice) | strongest available |
| Report review | accuracy against the plan; presentation and tone; a verifier for each new section | strongest, read-only |

Brief each agent like a new colleague: the goal, the files to read first, the exact output path, the rules
that bind it (claim tags, do-not-state, locale), what is already ruled out, and "return the path and a
short summary". Shared rules go in one brief file every agent reads (`plan/_chapter-brief.md`,
`design/brief.md`). Spot-check what comes back against its sources; agents report mistakes in the same
confident tone as findings. (Claude Code: send a wave's agents in one message so they run at once.)

## Independent review

The author never approves their own work. In order of preference:

1. **A subagent or remote agent** that wrote none of the work, told: "You did not write this. Read-only.
   Report findings with location and a fix."
2. **A fresh session** of any agent, given only the files under review and the same reviewer prompt.
3. **The user**, asked to review the PDF with a short list of what to check.
4. **A separate pass by yourself**, done only after the work is finished, from the reviewer prompt and the
   files alone; the delivery note then says the review was not independent.

## Version control

Keep the work in a repository the user chose, on a branch, in small commits, and open a pull request for
the user rather than merging. Do not format or commit files another agent is still writing. Push before
handing work to a remote agent: it sees only what is pushed. (Claude Code with worktree isolation in
background jobs: enter the worktree before spawning agents, and give agents the worktree path.)

## Remote agents

When the user has other machines running agents: check they are reachable first, send them self-contained
text or code jobs on their own branch, keep the PDF build, browser checks and private files where the
browser and files are, and run long jobs detached with the reply written to a file. A server that also runs
live services gets read-only or code-only jobs and nothing that touches those services without the owner's
yes.
