#!/bin/sh
# Lean-round queue for the #135 reliance-search experiment. Run from the harness dir under with-token.sh.
# Restored 2026-12-04 after a host crash wiped /tmp. Same forks, order and commands as the first version; changes:
# arms repo lives here rather than /tmp, a fork counts as finished only when its change has a recorded result
# (the old check also matched fork_of.commit, so it took interrupted forks as done), and 2 jobs by default, not 3.
PY=python3.12  # [local interpreter path removed]
H=../seeds/fixture/hidden; F=$H/m2f; R=../runs; L=$R/xseg
ARMS=../runs/xseg/lid-arms  # [absolute path removed]
export PACE_LOG=$L/pacing.log PACE_MARK=$L/.pacing-unread
one() { # arm-key change repeat
  key=$1; n=$2; k=$3; nn=$(printf %02d $n); fid=xs-$key-c$nn-r$k
  case $key in b) arm=lid-full; repo="";; *) arm=lid-xseg-$key; repo="--lid-repo $ARMS";; esac
  if ! grep -q '"agent_cost_usd"' $R/$fid/trajectory.json 2>/dev/null; then
    if [ -d $R/$fid ]; then
      mv $R/$fid $R/$fid.stopped-$(date +%s)
      docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
    fi
    sh pace.sh
    DISK_LOG=$L/disk.log sh disk_gate.sh
    $PY run_fork.py --variants $R/fixture-variants/v2 --variant full --arm $arm --policy bounded --change $n --repeat $k --replicate m2f-r$k --window 1m --oracle $F/oracle.md --change-script $F/change-script.md --owner-items $F/owner-items.json $repo --id $fid --runs $R > $L/$fid.fork.log 2>&1 || return
  fi
  if [ ! -f $R/$fid/grading/change-$nn/summary.json ]; then
    $PY grade_rust.py --id $fid --runs $R --oracle $F/oracle.md --change-script $F/change-script.md --probes $H/m2f-probes.md --guard-rows $F/guard-rows.json > $L/$fid.grade.log 2>&1
  fi
  # release this fork's volumes once graded; disk_gate.sh trims the VM's disk, and only when space is low
  [ -f $R/$fid/grading/change-$nn/summary.json ] && docker volume ls -q | grep -E "^ce-(gr-)?$fid-" | xargs docker volume rm >/dev/null 2>&1
  return 0
}
if [ "$1" = one ]; then shift; one "$@"; exit; fi
{
for k in 1 2 3 4 5; do for n in 16 17 18; do for key in c cplus d; do echo "$key $n $k"; done; done; done
for n in 16 17 18; do echo "b $n 1"; done
for k in 1 2 3 4 5; do for n in 21 22; do for key in b c cplus d; do echo "$key $n $k"; done; done; done
} | xargs -P ${JOBS:-2} -L 1 sh "$0" one
