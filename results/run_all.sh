#!/bin/zsh -i
# Detached full run: survives the Claude session ending. Keeps the Mac awake until scoring is done.
cd "$(dirname "$0")/.."
caffeinate -dimsu -w $$ &
echo "start $(date -u +%FT%TZ) pid $$" >> results/full_run.log
CAP_USD=97 python3 scripts/run.py go >> results/full_run.log 2>&1
echo "go exited $? $(date -u +%FT%TZ)" >> results/full_run.log
python3 scripts/run.py score > results/score_all.log 2>&1
python3 scripts/run.py costs > results/costs_table.txt 2>&1
echo "done $(date -u +%FT%TZ)" >> results/full_run.log
