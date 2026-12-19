#!/bin/sh
# Claude Code status line: shows this session's progress line under the input box.
# Install: copy to ~/.claude/statusline.sh, chmod +x, and add to ~/.claude/settings.json:
#   "statusLine": {"type": "command", "command": "~/.claude/statusline.sh"}
# The agent writes one line to ~/.cache/long-haul/<session id> at every milestone:
#   echo 'docs-migration 55% · pages-b waits on you · next report 07:34' > ~/.cache/long-haul/$CLAUDE_CODE_SESSION_ID
input=$(cat)
id=$(printf '%s' "$input" | sed -n 's/.*"session_id" *: *"\([^"]*\)".*/\1/p')
f="$HOME/.cache/long-haul/$id"
[ -n "$id" ] && [ -f "$f" ] || exit 0
age=$(( ($(date +%s) - $(stat -f %m "$f" 2>/dev/null || stat -c %Y "$f")) / 60 ))
printf '%s · %sm ago\n' "$(head -n 1 "$f")" "$age"
