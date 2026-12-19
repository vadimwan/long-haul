# long-haul

A skill that keeps long-running agent sessions from getting stuck: a short report every 3-10 minutes, stalled jobs flagged early and auto-healed, blockers surfaced and reported to a human asap.

Works with Claude Code, Codex and any agent that reads `SKILL.md` skills.

![Left: an agent without the skill, busy with tool calls; a worker's question sits in a log line and you have to ask for progress. Right: with the skill, a 3-block report every 10 minutes with a link to the live report page, and a status line under the input box.](docs/hero-v2.png)

## Problems it solves

1. No regular, clear progress reports
2. Stuck or stale subagents and processes
3. Endless improvement work (vague success criteria)
4. No intermediate results to review
5. So it's hard to steer the session
6. No clear list of blockers that need a human

## Why, when there is /goal?

long-haul complements `/goal`, `/loop` and similar commands. It is not a replacement. A goal command keeps the agent going until the job is done. long-haul shows you what happens on the way:

- what changed in the last 10 minutes, without asking;
- what is stuck, silent or waiting on you, with a link to act;
- whether the machines are busy and none is running out of memory;
- where to check every result in 1 click.

Similar commands: Claude Code `/goal`, `/loop`, background tasks and scheduled runs; Codex CLI `/goal`; Cursor cloud agents.

## 5 practices

1. **Brief**<br>
   Goal, scope, permissions, their own folder, pinned inputs. Fresh agent per round.

2. **Short reports, often**<br>
   On every watcher fire: a bold time line, then Done / Running / Needs you, 1 short line per item, the report link last. A status line under the input box answers "where are we" at a glance.

3. **Watchers**<br>
   A job watcher, a stale detector, a machine balancer and an independent pace monitor run in the background.

4. **Live reviewable report**<br>
   Local, clickable, sorted by latest change, live result next to screenshots, side by side for disputed items.

5. **Success criteria**<br>
   Agreed scope and a stop condition. 1 review per round; once its items land, the rest goes to a backlog. Fix first, clean up at the end.

## Install

Claude Code plugin:

```
/plugin marketplace add vadimwan/long-haul
/plugin install long-haul@long-haul
```

Any agent that supports skills (Codex, Cursor, Claude Code and others). Installs into the current project; add `-g` for all projects:

```sh
npx skills add vadimwan/long-haul
```

Or copy the folder by hand:

```sh
git clone https://github.com/vadimwan/long-haul
cp -r long-haul/skills/long-haul ~/.claude/skills/   # Claude Code
cp -r long-haul/skills/long-haul ~/.agents/skills/   # Codex
```

The skill loads on long jobs. To call it by name, use `/long-haul:long-haul` after a plugin install, or `/long-haul` after a manual copy.

## Examples

- [examples/brief.md](examples/brief.md): a brief for 1 worker.
- [examples/blind-run](examples/blind-run): the scenario, every reply in the picture above, and the commands to reproduce them.
- [examples/report](examples/report): the live report page with sample data and a screenshot.

```sh
cd examples/report && python3 -m http.server 3650
# open http://localhost:3650/report.html
```

The status line script is `skills/long-haul/assets/statusline.sh`; install steps are at its top. The page template is `skills/long-haul/assets/report.html`. It has no dependencies and reads `report.json` from the same folder; the format is documented at the top of the file.

## License

MIT
