# long-haul

A skill for agent jobs that run for hours or days. It works with Claude Code and any agent that reads `SKILL.md` skills.

A goal command says what "done" means. long-haul keeps the job moving, visible and finishing.

![Left: an agent without the skill, busy with tool calls; a worker's question sits in a log line and you have to ask for progress. Right: with the skill, a three-block report every 10 minutes with a link to the live report page, and a status line under the input box.](docs/hero.png)

The right side is unedited output from fresh agents with the skill, woken by a watcher on a frozen copy of the job; see [examples/blind-run](examples/blind-run). The left side is a reconstruction of a typical session without watchers.

## Five practices

1. **Brief agents like peers.** Goal, scope, stop condition, permissions, their own folder, pinned inputs. Fresh agent per round.
2. **Small reports, often.** On every watcher fire: a bold time line, then Done / Running / Needs you, one short line per item, the report link last. A status line under the input box answers "where are we" at a glance.
3. **Never trust silence.** A job watcher, a stale detector, a machine balancer and an independent pace monitor run in the background.
4. **One live report page.** Local, clickable, sorted by latest change, live result next to screenshots, side by side for disputed items.
5. **Finish.** Fix first, one review per round, backlog the rest, clean up.

## Install

Claude Code plugin:

```
/plugin marketplace add vadimwanders/long-haul
/plugin install long-haul@long-haul
```

Any agent that supports skills:

```sh
npx skills add vadimwanders/long-haul
```

Or copy the folder by hand:

```sh
git clone https://github.com/vadimwanders/long-haul
cp -r long-haul/skills/long-haul ~/.claude/skills/
```

The skill loads on long jobs, or call it by name: `/long-haul`.

## Examples

- [examples/brief.md](examples/brief.md): a brief for one worker.
- [examples/blind-run](examples/blind-run): the scenario, every reply in the picture above, and the commands to reproduce them.
- [examples/report](examples/report): the live report page with sample data.

```sh
cd examples/report && python3 -m http.server 3650
# open http://localhost:3650/report.html
```

The status line script is `skills/long-haul/assets/statusline.sh`; install steps are at its top. The page template is `skills/long-haul/assets/report.html`. It has no dependencies and reads `report.json` from the same folder; the format is documented at the top of the file.

## License

MIT
