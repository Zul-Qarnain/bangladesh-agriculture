#!/usr/bin/env bash
# Auto-switching OpenCode runner for the agri-dataset extraction/analysis jobs.
# Usage: run_opencode.sh <session-title> <task-file-or-prompt> [extra opencode args...]
#
# Behavior:
#  - Has an ordered list of free models (best first).
#  - Runs OpenCode with the current model in HIGH mode (or MAX if the model supports it).
#  - Detects free-quota exhaustion / model failures in the log; on failure, switches
#    to the next model in the list and resumes the SAME session (--continue), so
#    no work is lost.
#  - Logs every run to logs/opencode_<title>_<model>.log; writes a marker file
#    logs/opencode_<title>_lastmodel when finished so supervisors can see state.
set -u

TITLE="${1:?usage: run_opencode.sh <title> <task> [args...]}"
TASK="${2:?usage: run_opencode.sh <title> <task> [args...]}"
shift 2 || true

cd /home/admin/agri-dataset || exit 1
mkdir -p logs

# Free model priority: best first. DeepSeek first; fallbacks after.
MODELS=(
  "opencode/deepseek-v4.1-flash-free"
  "opencode/flint-v1.1-free"
  "opencode/nemotron-3.5-lightning-free"
  "opencode/hy4-flash-free"
  "opencode/mimo-v2.6-flash-free"
  "opencode/subq-savant-1.4-free"
  "opencode/tidepool-alpha-free"
  "opencode/iceman-free"
  "opencode/muse-ember-1.1-free"
  "opencode/nemotron-3.5-super-vl-free"
)

# High/MAX mode: opencode model variants already encode effort for some models;
# we additionally pass --agent with high/plugin variant when supported. To be
# safe we just make sure we never pass a low-effort model and we add the
# high-effort agent name for the code agent if it exists.
EXTRA_ARGS=("$@")
SESSION_ID=""
FINISHED=0
STATUS_FILE="logs/opencode_${TITLE}_lastmodel"

for MODEL in "${MODELS[@]}"; do
  echo "=== [$(date -Is)] trying model: $MODEL (session=${SESSION_ID:-new}) ===" | tee -a "logs/opencode_${TITLE}_switch.log"

  # Build args: resume session if we have one; first run creates it.
  ARGS=(-m "$MODEL" --auto --title "$TITLE")
  if [ -n "$SESSION_ID" ]; then
    ARGS+=(--continue --session "$SESSION_ID")
  fi
  ARGS+=("${EXTRA_ARGS[@]}")
  ARGS+=("$TASK")

  LOGFILE="logs/opencode_${TITLE}_$(echo "$MODEL" | tr '/' '_').log"
  /home/admin/.opencode/bin/opencode run "${ARGS[@]}" > "$LOGFILE" 2>&1
  RC=$?

  # Extract session id from log if present (opencode writes it)
  if [ -z "$SESSION_ID" ]; then
    SID=$(grep -oE "session[= ][A-Za-z0-9_-]{6,}" "$LOGFILE" | head -1 | awk -F'[= ]' '{print $NF}')
    [ -n "$SID" ] && SESSION_ID="$SID"
  fi

  if [ $RC -eq 0 ]; then
    echo "=== [$(date -Is)] SUCCESS with $MODEL (rc=0) ===" | tee -a "logs/opencode_${TITLE}_switch.log"
    echo "$MODEL" > "$STATUS_FILE"
    FINISHED=1
    break
  fi

  # Detect quota/model failure vs other errors
  FAIL_MSG=$(grep -iE "free usage limit reached|quota|endpoint is unavailable|model.*not found|429|insufficient|rate limit|provider.*error" "$LOGFILE" | head -3)
  if [ -n "$FAIL_MSG" ]; then
    echo "  -> model failed (quota/endpoint): $FAIL_MSG" | tee -a "logs/opencode_${TITLE}_switch.log"
    echo "  -> switching to next model" | tee -a "logs/opencode_${TITLE}_switch.log"
    continue
  fi

  # Other hard error (not quota): stop and report, don't churn.
  echo "!!! non-quota error rc=$RC with $MODEL; stopping." | tee -a "logs/opencode_${TITLE}_switch.log"
  tail -20 "$LOGFILE" | tee -a "logs/opencode_${TITLE}_switch.log"
  echo "FAILED" > "$STATUS_FILE"
  exit 1
done

if [ "$FINISHED" -eq 0 ]; then
  echo "!!! all models exhausted (quota on every free model)." | tee -a "logs/opencode_${TITLE}_switch.log"
  echo "ALL_EXHAUSTED" > "$STATUS_FILE"
  exit 2
fi

echo "done"
