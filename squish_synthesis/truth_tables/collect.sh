#!/bin/sh
# Gather every candidate circuit into final/cands/NAME/SOURCE.qasm (re-runnable; overwrites copies).
# LENORE env = ssh host alias (default lenore_remote).
cd "$(dirname "$0")"
H=${LENORE:-lenore_remote}; R=fermion_primitives_runs/pipe
mkdir -p final/stage/lenore
rsync -a --include='*/' --include='*.qasm' --exclude='*' -e ssh \
  $H:$R/qasm $H:$R/cand $H:$R/xag/run11 $H:$R/xag/run648 final/stage/lenore/ 2>/dev/null
put() { [ -f "$2" ] || return 0; mkdir -p final/cands/$1; cp "$2" final/cands/$1/$3.qasm; }
for f in final/stage/lenore/qasm/*.qasm; do n=$(basename $f .qasm); put $n $f pipe; done
for f in final/stage/lenore/cand/*-[0-9].qasm; do b=$(basename $f .qasm); n=${b%-*}; put $n $f pipe_cand${b##*-}; done
for d in final/stage/lenore/run11/*/; do n=$(basename $d); put $n $d/best.qasm xag11; put $n $d/best_cheap.qasm xag11_cheap; done
for d in final/stage/lenore/run648/*/; do n=$(basename $d); put $n $d/$n/best.qasm xag648; done
for f in run_local/qasm/*.qasm; do n=$(basename $f .qasm); put $n $f pipe_local; done
for f in run_local/cand/*-[0-9].qasm; do b=$(basename $f .qasm); n=${b%-*}; put $n $f pipe_local_cand${b##*-}; done
for d in xag/run_all/*/; do n=$(basename $d); put $n $d/best.qasm xag_all; done
for s in exor sat old; do for d in xag/alt/run_$s/*/; do n=$(basename $d); put $n $d/best.qasm xag_alt_$s; done; done
SP=${SCRATCH_XAG:-}; [ -n "$SP" ] && for d in $SP/*/; do n=$(basename $d); put $n $d/best.qasm xag_first; done
for f in qasm/*.qasm; do n=$(basename $f .qasm); [ -f run_local/pla/$n.pla ] && put $n $f round1; done
echo "tables: $(ls final/cands | wc -l)  candidates: $(ls final/cands/*/*.qasm | grep -vc '\.\(qz\|pz\)\.qasm')"
