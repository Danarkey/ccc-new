#!/bin/bash
# Starts a local web server for the CCC build and opens the canvas.
# The full-size mockups live in ./mockups, so this folder is all the canvas needs.
DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR" || exit 1
PORT=8000
while lsof -i :$PORT >/dev/null 2>&1; do PORT=$((PORT+1)); done
echo "Cairns Convention Centre build"
echo "Serving $(pwd) at http://localhost:$PORT"
echo "Leave this window open while you look. Close it (or press Ctrl+C) to stop."
( sleep 1; open "http://localhost:$PORT/canvas.html" ) &
python3 -m http.server $PORT
