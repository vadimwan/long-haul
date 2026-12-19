# Blind run

The right side of the picture in the main README comes from here.

A docs migration with 3 workers on 2 machines, frozen at 07:14 and at 07:24. At each point a fresh Claude Code agent with the long-haul skill got only the message a watcher sends, for example `[watcher 07:14] 10-minute poll fired.` It was not told it was part of a test. It had read-only tools, no user settings or memory, and its own empty folder with no access to other runs.

What happens in the job:

- 06:45: the search worker starts a full site build on buildbox, which then logs nothing.
- 07:13: the pages-b worker asks a question and stops until it gets an answer.
- buildbox sits at 99% CPU and 88% memory.

The 07:14 report is the first one that can show the question. Without a watcher, nothing reports it until someone asks.

## Files

- `scenario/`: the job as the agent saw it at 07:24.
- `make-snapshot.py`: builds the job at any time of day, for example `python3 make-snapshot.py 07:14 /tmp/tick`.
- `ticks/`: every reply, unedited. Each tick ran twice and the picture uses run 1 of each. Run 2 of both ticks opened with a sentence before the time line, which the skill forbids.

## Reproduce

```sh
python3 make-snapshot.py 07:14 /tmp/tick && cd /tmp/tick
claude -p --setting-sources project --strict-mcp-config --disable-slash-commands --no-session-persistence \
  --append-system-prompt-file <path to>/skills/long-haul/SKILL.md \
  --allowedTools Read Glob Grep 'Bash(ls:*)' 'Bash(cat:*)' 'Bash(tail:*)' \
  -- "[watcher 07:14] 10-minute poll fired."
```
