---
name: long-haul
description: Run agent jobs that last hours or days without losing the plot. Use when a task will outlive one sitting - overnight builds, multi-agent efforts, long test or migration runs, work spread over several machines or sessions. Covers how to brief agents, how to report progress, which watchers to keep running, the live report page, and how to finish. Complements a goal or loop command; it does not replace one.
---

# Long haul

A goal command says what "done" means. This skill keeps a long job moving, visible and finishing. Apply all five practices from the first hour, not after something goes wrong.

## 1. Brief every agent like a peer

The brief is the only context an agent has. Each brief states:

- **Goal and scope**: what to change and what to leave alone.
- **Done and stop condition**: the checks that prove it, and when to stop even if more could be improved.
- **Permissions**: may it push, merge, deploy, delete?
- **Its own folder**: "work and clean up only inside `<dir>`". Parallel agents that share a scratch folder delete each other's work.
- **Pinned inputs**: copy the versions of tools, docs and data it relies on at start, so changes elsewhere cannot break it mid-run.

Write principles, not lists of cases; the agent has common sense. Start a fresh agent with a short brief for each round; a session resumed for days burns tokens replaying its context. Technical choices belong to the agent. It asks a person only for direction missing from the brief, once, in a message that stands on its own.

## 2. Small reports, often, in three blocks

Report on every watcher fire, every 3 to 10 minutes, not once at the end. Many small reports beat one long one: a blocker reaches the person minutes after it appears, not hours later inside a wall of text.

Each report is read in five seconds. A bold time line, then the three blocks with a blank line between them. One line per item: the item name, a colon, its state in under ten words. A question is one line too, under twenty words: the choice and your pick. The report page link is the last line; nothing comes after it. Reasons, caveats, numbers and what you could not check go to the report page.

```
**14:20 · 3 h in · 60%**

✅ iOS tests: 412/412 green

⏳ Android tests: 180/400, ETA 14:50
⏳ Release notes: ETA 14:35

🙋 Demo login for store review: reuse the test account (recommended) or make a new one?

http://localhost:3650
```

Done lists only what finished since the last report; if nothing did, leave the block out. "Needs you" with nothing in it is also left out.

Every question in "Needs you" stands on its own, because the reader has been away: what happened, the options with their cost, your recommendation. Decide everything else yourself and report the decision under Done. Do not list items there just to look busy; it costs the reader attention.

Keep a one-line status under the input box, so a glance at the screen answers "where are we" without asking: `<task> <pct>% · <stage> · <next step or ETA>`, plus its age. Overwrite it at every milestone and watcher fire; a stale line is worse than none. The percent is honest, from phases and real durations. In Claude Code, `assets/statusline.sh` shows the first line of `~/.cache/long-haul/$CLAUDE_CODE_SESSION_ID`.

## 3. Keep watchers running; never trust silence

Silence usually means stuck, finished unseen, or waiting on you. Run these from the start:

- **Job watcher**: wakes on any event from a delegated job (note, question, state change), and polls on a fixed interval anyway: 10 minutes normally, 3 near a decision point. Re-arm it in the same turn it fires. Never write "watcher armed" without checking it runs.
- **Stale detector**: a job silent for more than 30 minutes gets a direct look: its processes, newest files, logs. Message it, or fix the blocking wait loop.
- **Balancer**: keeps every machine loaded. Floor around 45% CPU so no machine idles; ceiling 90% memory, and lower CPU on the machine that runs your terminal so it never freezes. When a machine drops below the floor, dispatch the next item from a `queue.md`.
- **Pace monitor**: an independent agent every 15 minutes reads the progress data and history, flags flat progress or slowdowns, and advises. Apply its advice only when quality stays the same, and say so when you reject it.

Watcher loops wait on files or counts, never on `pgrep -f`, which matches itself.

## 4. One live report page, linked in every update

Serve a local HTML page (`assets/report.html` is a starting point) and put its link in every update, even when it is slightly behind. The person keeps it open and checks it between updates.

- **Functional, not decorative.** No hero, no marketing copy, no emoji walls. Counts at the top, items below.
- **Everything clickable.** Each item opens its evidence: logs, diff, screenshot, the live result.
- **Sort by latest change** by default, so the reviewer sees only what is new since last look. Filter by verdict.
- **Live next to recorded.** Embed the running result in an iframe next to its screenshot, so a quick test is one click.
- **Side by side for anything disputed**: expected vs actual, before vs after, at the same size.
- **Verdicts from a judge.** An LLM looking at both images decides "match", "bug: what and where" or "wrong state", with one line of reason. Pixel thresholds reject things that look identical.
- **The bigger the report, the simpler each view.** Short text; detail on click.
- **No signs of AI.** No eyebrow labels, pulsing badges, gradients, or copy that explains the tooling. Check the page against [LLM UI Smells](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb).

## 5. Finish the job

- **Fix first.** A reported defect gets a fix in minutes; rules, guards and tests come after the fix is live.
- **One independent review per round, early.** Its findings are the round's scope. Once the agreed items land, only a wrong fact or a broken flow reopens the work; everything else goes to a backlog the person sees once.
- **Clean up**: stop servers, devices, watchers and temporary files you started; remove finished worktrees. Leave each machine as idle as you found it.
