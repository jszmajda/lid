#!/bin/sh
# Start the queue with a disk guard beside it, detached from any Claude session. Resumable: run it again after a stop.
cd docs/research/cost-eval/harness || exit 1  # [absolute path removed; run from the repository root]
D=../runs/xseg-declared; FLOOR=${FLOOR:-10}
pgrep -f 'xseg-declared/queue.sh' >/dev/null && { echo "already running"; exit 1; }
rm -f $D/STATUS
../plumbing/with-token.sh sh ../runs/xseg-declared/queue.sh >> $D/logs/queue.log 2>&1 &
q=$!; echo $q > $D/queue.pid
while kill -0 $q 2>/dev/null; do
  sleep 30
  d=$(df -g / | tail -1 | awk '{print $4}')
  if [ "$d" -lt "$FLOOR" ]; then
    pkill -f 'xseg-declared/queue.sh'; pkill -f 'run_fork.py.*--id x[sd]-'; pkill -f 'grade_rust.py --id x[sd]-'
    echo "stopped: low disk ${d}G at $(date)" > $D/STATUS; exit 1
  fi
done
echo "finished at $(date)" > $D/STATUS
