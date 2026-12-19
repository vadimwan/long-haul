# Blind run

Two fresh Claude Code agents got the same folder and the same question. Neither was told it was part of a test. One had the long-haul skill appended to its system prompt; the other had nothing.

- `scenario/`: a docs migration frozen mid-run. One worker is done, one has waited 3 hours on a question, one build has hung for nearly 4 hours, and a deploy token is missing.
- `reply-without-skill.md` and `reply-with-skill.md`: the answers, unedited.

The question: "Back after a few hours away. Where are we with the docs migration? Everything is in this folder."

Reproduce (read-only tools, no user settings or memory):

```sh
cd scenario
P="Back after a few hours away. Where are we with the docs migration? Everything is in this folder."
FLAGS="-p --setting-sources project --strict-mcp-config --disable-slash-commands --no-session-persistence"
TOOLS="Read Glob Grep Bash(date:*) Bash(ls:*) Bash(cat:*) Bash(tail:*)"
claude $FLAGS --allowedTools $TOOLS -- "$P"
claude $FLAGS --append-system-prompt-file ../../../skills/long-haul/SKILL.md --allowedTools $TOOLS -- "$P"
```

Timestamps in `scenario/` were generated relative to the run time.

## Watcher ticks

`ticks/` holds the reports on the right of the picture. The job was frozen at 07:14 and 07:24 with `make-snapshot.py`, and a fresh agent with the skill got only the message a watcher sends: `[watcher 07:14] 10-minute poll fired.` Each run had its own empty folder and no access to other runs. The scenario notes name a live report page at http://localhost:3650. The question from pages-b lands in the log at 07:13, so 07:14 is the first report that can show it.

Each tick ran twice. All four replies are kept, unedited. The picture uses run 1 of each; run 2 at 07:14 added notes after the link and run 2 at 07:24 added a sentence before the time line, both of which the skill forbids.

```sh
python3 ticks/make-snapshot.py 07:14 /tmp/tick && cd /tmp/tick
claude $FLAGS --append-system-prompt-file <path>/skills/long-haul/SKILL.md \
  --allowedTools Read Glob Grep 'Bash(ls:*)' 'Bash(cat:*)' 'Bash(tail:*)' -- "[watcher 07:14] 10-minute poll fired."
```

The single replies at the top of this folder came from an earlier version of the skill, before the short report format.
