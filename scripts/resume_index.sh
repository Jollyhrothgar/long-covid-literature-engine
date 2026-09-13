#!/bin/bash
# Resume the passage-index embedding in the background (safe to run any time; picks up where it stopped).
# Pause again with:  pkill -f resume_index.sh; pkill -f "mr index embed"
cd "$(dirname "$0")/.."
if pgrep -f "mr index embed" > /dev/null; then echo "already running"; exit 0; fi
nohup bash -c 'uv run mr index embed && uv run mr index stats' > data/logs/index_resume.log 2>&1 &
disown
echo "resumed in background; progress: tail -c 200 data/logs/index_resume.log  or  uv run mr index stats"
