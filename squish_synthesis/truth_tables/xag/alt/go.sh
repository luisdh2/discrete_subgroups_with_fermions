#!/bin/sh
cd /home/hlamm/Desktop/QC/fermion_primitives/truth_tables/xag
for s in exor sat old; do
  names=$(ls alt/esop_$s | sed 's/.best.pla//')
  ESOPDIR=$PWD/alt/esop_$s WORKERS=6 TOP=2 python3 run_xag.py alt/run_$s $names > alt/$s.log 2>&1
done
echo ALT FINISHED >> alt/sat.log
