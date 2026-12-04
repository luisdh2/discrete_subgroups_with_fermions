#!/bin/sh
# Deep pass on every table in DIR/pla:  exorcism -> SAT polish (warm start, SATSECS per call) -> mockturtle from the SAT ESOP
# (exorcism ESOP if SAT produced nothing) -> quizx scoring, pyzx full_optimize on the TOP best.  Results: DIR/log.txt (RESULT lines).
# Usage: run_deep.sh DIR [P=8] [SATSECS=120, 0 = skip SAT] [TOP=1, 0 = quizx only]      (run from pipe/xag; python = ../../venv/bin/python or $PY)
D=$(cd "$1" && pwd); P=${2:-8}; SS=${3:-120}; TOP=${4:-1}
cd "$(dirname "$0")"; X=$(pwd); PY=${PY:-$X/../../venv/bin/python}
mkdir -p $D/esop $D/esop_sat
ls $D/pla | sed 's/.pla$//' | xargs -P $P -I{} sh -c "
  [ -s $D/esop/{}.best.pla ] || $PY $X/../exor_driver.py $D/pla/{}.pla $D/esop/{}.best.pla 2 4 > /dev/null 2>&1
  if [ $SS = 0 ]; then cp $D/esop/{}.best.pla $D/esop_sat/{}.best.pla; elif [ ! -s $D/esop_sat/{}.best.pla ]; then
    K=\$(grep -m1 '^.p ' $D/esop/{}.best.pla | cut -d' ' -f2)
    $PY $X/../esop_sat.py $D/pla/{}.pla $D/esop_sat/{}.best.pla \$K $SS $D/esop/{}.best.pla > $D/esop_sat/{}.log 2>&1
    [ -s $D/esop_sat/{}.best.pla ] || cp $D/esop/{}.best.pla $D/esop_sat/{}.best.pla
  fi"
TT=$D/pla ESOPDIR=$D/esop_sat WORKERS=$P TOP=$TOP $PY $X/run_xag_codes.py $D/run $(ls $D/pla | sed 's/.pla$//') > $D/log.txt 2>&1
echo DEEP FINISHED >> $D/log.txt
