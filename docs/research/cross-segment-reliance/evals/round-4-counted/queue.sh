#!/bin/sh
# Phase 5 round (PREREG.md). Same fork and grading commands as runs/xseg-cascade/queue.sh, with the keyed change
# script for the owner and the unkeyed one for the graders; 2 jobs, behind pace.sh and disk_gate.sh; resumable.
PY=python3.12  # [local interpreter path removed]
H=../seeds/fixture/hidden; F=$H/m2f; R=../runs; D=$R/xseg-phase5; L=$D/logs
REVISED=<checkout of this PR's branch>  # [absolute path removed]
export PACE_LOG=$L/pacing.log PACE_MARK=$L/.pacing-unread
one() { # condition version change repeat; conditions: released revised; versions: none (v2-neutral full), doc (v2-neutral full-doc)
  c=$1; v=$2; n=$3; k=$4; nn=$(printf %02d $n); fid=x5-$c-$v-c$nn-r$k
  case $v in none) set_=v2-neutral; variant=full;; doc) set_=v2-neutral; variant=full-doc;; esac
  case $c in released) arm="--arm lid-full";; revised) arm="--arm lid-xseg-phase5 --lid-repo $REVISED";; esac
  if ! grep -q '"agent_cost_usd"' $R/$fid/trajectory.json 2>/dev/null; then
    if [ -d $R/$fid ]; then
      mv $R/$fid $R/$fid.stopped-$(date +%s)
      docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
    fi
    sh pace.sh
    DISK_LOG=$L/disk.log sh disk_gate.sh
    $PY run_fork.py --variants $R/fixture-variants/$set_ --variant $variant $arm --policy bounded --change $n \
      --repeat $k --replicate m2f-r$k --window 1m --oracle $F/oracle.md --change-script $D/change-script.md \
      --owner-items $F/owner-items.json --id $fid --runs $R > $L/$fid.fork.log 2>&1 || return
  fi
  if [ ! -f $R/$fid/grading/change-$nn/summary.json ]; then  # graded with the unkeyed M2f script
    $PY grade_rust.py --id $fid --runs $R --oracle $F/oracle.md --change-script $F/change-script.md \
      --probes $H/m2f-probes.md --guard-rows $F/guard-rows.json > $L/$fid.grade.log 2>&1
  fi
  [ -f $R/$fid/grading/change-$nn/summary.json ] && docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
  return 0
}
if [ "$1" = one ]; then shift; one "$@"; exit; fi
list() { for k in 1 2 3 4 5 6 7 8; do for n in 16 17; do [ $n = 17 ] && [ $k -gt 5 ] && continue
  for v in none doc; do for c in released revised; do echo "$c $v $n $k"; done; done; done; done; }
if [ "$1" = print ]; then list; exit; fi
[ -n "$1" ] && { echo "unknown argument: $1 (use: print, one, or nothing)"; exit 2; }
list | xargs -P ${JOBS:-2} -L 1 sh "$0" one
