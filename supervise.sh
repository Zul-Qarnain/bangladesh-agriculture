#!/bin/bash
# Supervision script: checks VPS extraction job status, appends to supervision.log
KEY=/home/admin/vps/LightsailDefaultKey-ap-south-1.pem
HOST=admin@3.111.214.209
LOG=/home/admin/agri-dataset/supervision.log
TS=$(date +%Y-%m-%dT%H:%M:%S)

OUT=$(timeout 40 ssh -o StrictHostKeyChecking=no -o ConnectTimeout=15 -i "$KEY" "$HOST" \
  'ps aux | grep "[o]pencode run" | wc -l; echo "--deliv--"; ls -la /home/admin/agri-dataset/*.csv /home/admin/agri-dataset/validate_report.txt /home/admin/agri-dataset/AGENT_REPORT.md 2>/dev/null; echo "--log--"; tail -8 /home/admin/agri-dataset/logs/opencode_run1.log 2>/dev/null' 2>&1)

PROCS=$(echo "$OUT" | head -1 | tr -d ' ')
FILES=$(echo "$OUT" | grep -c '\.csv\|validate_report\|AGENT_REPORT')
{
  echo "=== $TS ==="
  echo "opencode_procs=$PROCS"
  echo "deliverables_count=$FILES"
  echo "$OUT" | tail -20
} >> "$LOG"

# Print a one-line summary for cron delivery
echo "[$TS] opencode_procs=$PROCS deliverables=$FILES"
