#!/bin/sh
# Start the queue with a disk guard beside it, both detached from any Claude session. Resumable: run it again after a stop.
cd docs/research/cost-eval/harness || exit 1  # [absolute path removed; run from the repository root]
L=../runs/xseg; FLOOR=${FLOOR:-10}
pgrep -f 'xseg-queue.sh' >/dev/null && { echo "already running"; exit 1; }
rm -f $L/STATUS
../plumbing/with-token.sh sh ../runs/xseg/xseg-queue.sh >> $L/queue.log 2>&1 &
q=$!; echo $q > $L/queue.pid
while kill -0 $q 2>/dev/null; do
  sleep 30
  d=$(df -g / | tail -1 | awk '{print $4}')
  if [ "$d" -lt "$FLOOR" ]; then
    pkill -f xseg-queue.sh; pkill -f 'run_fork.py.*xs-'; pkill -f 'grade_rust.py --id xs-'
    echo "stopped: low disk ${d}G at $(date)" > $L/STATUS; exit 1
  fi
done
echo "finished at $(date)" > $L/STATUS
