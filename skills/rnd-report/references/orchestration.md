# Orchestration

The work splits naturally into independent pieces: dossiers, plan chapters, comps, reviews. When the host
can run subagents (or remote agents), run those pieces in parallel and keep the integration, the
decisions and the report's words with the orchestrator. Without subagents, do the same pieces in the same
order yourself; the gates do not change.

## Waves

| Wave | Pieces | Model strength |
|---|---|---|
| Research | one agent per dossier; a separate price pass | strongest for domain and compliance; standard for the rest |
| Plan | the orchestrator writes decisions and the chapter brief; one agent per chapter | strongest for data, security and design-critical chapters |
| Plan review | completeness reviewer; consistency reviewer; then the same chapter agents conform | strongest |
| Screens | a lead builds the shared look and the main screen; then one agent per area | strong design model |
| Report | the orchestrator writes the parts (one voice) | strongest available |
| Report review | accuracy against the plan; presentation and tone; a verifier for each new section | strongest, read-only |

Send a wave's agents in one message so they run at once. Brief each like a new colleague: the goal, the
files to read first, the exact output path, the rules that bind it (tags, do-not-state, locale), what is
already ruled out, and "return the path and a short summary". Shared rules go in one brief file every
agent reads (`plan/_chapter-brief.md`, `design/brief.md`), not repeated in every prompt.

## Rules

- **The author never approves their own work.** Every review goes to an agent that did not write the work,
  told "You did not write this. Read-only."
- **Read what comes back.** Spot-check claims against sources; agents return confident mistakes in the
  same tone as their findings.
- **Do not format or commit files an agent is still writing.**
- **Ask agents to save early** (commit, or write the file) so a dropped connection loses nothing.
- **Continue an agent** (when the host allows it) for its second pass instead of briefing a new one; it
  keeps its context.

## Version control and isolation

- Keep the work in a repository the user chose, on a branch, with small commits (`docs(report): …`).
- In hosts that isolate background work in git worktrees, create and enter the worktree **before**
  spawning agents, and give agents the worktree path: agents started earlier can lose write access.
- Push before dispatching remote agents: they see only what is pushed.
- Never push to the default branch, force-push or merge unless the user asked; open a pull request.

## Remote machines

If the user has other machines with agents (a build server, a VPS):

- Check they are reachable first, and re-check when the user says one came back.
- Send them code-only or text-only jobs with self-contained prompts; keep browser checks, local files,
  private photographs and the PDF build where the browser and files are.
- Run long jobs detached with the reply written to a file, and poll briefly; a dropped terminal session
  otherwise loses the reply.
- A production server runs only read-only or code-only jobs, never anything that touches its live
  services, unless the owner says yes.
- One job, one branch, one worktree. Workers push branches; the orchestrator reviews and integrates.
