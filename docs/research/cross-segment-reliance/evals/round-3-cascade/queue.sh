#!/bin/sh
# Cascade round (PREREG.md). Run from the harness dir under with-token.sh. Same fork and grading commands as the
# declared round (runs/xseg-declared/queue.sh); 2 jobs, behind pace.sh and disk_gate.sh; resumable.
PY=python3.12  # [local interpreter path removed]
H=../seeds/fixture/hidden; F=$H/m2f; R=../runs; L=$R/xseg-cascade/logs
ARMS=../runs/xseg/lid-arms  # [absolute path removed]
export PACE_LOG=$L/pacing.log PACE_MARK=$L/.pacing-unread
one() { # group change repeat; groups: none doc code both (cascade skill), tests (released skill, expectation tests)
  v=$1; n=$2; k=$3; nn=$(printf %02d $n)
  case $v in
    none) fid=xc-none-c$nn-r$k; set_=v2; variant=full; arm="--arm lid-xseg-cascade --lid-repo $ARMS";;
    tests) fid=xt-c$nn-r$k; set_=v2-tests; variant=full-tests; arm="--arm lid-full";;
    *) fid=xc-$v-c$nn-r$k; set_=v2-decl; variant=full-$v; arm="--arm lid-xseg-cascade --lid-repo $ARMS";;
  esac
  if ! grep -q '"agent_cost_usd"' $R/$fid/trajectory.json 2>/dev/null; then
    if [ -d $R/$fid ]; then
      mv $R/$fid $R/$fid.stopped-$(date +%s)
      docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
    fi
    sh pace.sh
    DISK_LOG=$L/disk.log sh disk_gate.sh
    $PY run_fork.py --variants $R/fixture-variants/$set_ --variant $variant $arm --policy bounded --change $n --repeat $k --replicate m2f-r$k --window 1m --oracle $F/oracle.md --change-script $F/change-script.md --owner-items $F/owner-items.json --id $fid --runs $R > $L/$fid.fork.log 2>&1 || return
  fi
  if [ ! -f $R/$fid/grading/change-$nn/summary.json ]; then
    $PY grade_rust.py --id $fid --runs $R --oracle $F/oracle.md --change-script $F/change-script.md --probes $H/m2f-probes.md --guard-rows $F/guard-rows.json > $L/$fid.grade.log 2>&1
  fi
  # release this fork's volumes once graded; disk_gate.sh trims the VM's disk, and only when space is low
  [ -f $R/$fid/grading/change-$nn/summary.json ] && docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
  return 0
}
if [ "$1" = one ]; then shift; one "$@"; exit; fi
list() { for k in 1 2 3 4 5; do for n in 16 17; do for v in none doc code both tests; do echo "$v $n $k"; done; done; done; }
if [ "$1" = print ]; then list; exit; fi
[ -n "$1" ] && { echo "unknown argument: $1 (use: print, one, or nothing)"; exit 2; }
list | xargs -P ${JOBS:-2} -L 1 sh "$0" one
