#!/bin/sh
# Run tables locally from the BACK of lenore's queue; claim each on lenore first (mkdir is atomic) so nothing runs twice.
cd "$(dirname "$0")"
R=lenore:fermion_primitives_runs/pipe
grep -v S648 names.txt | tac | while read n; do grep -q "^BEST" results/$n.txt 2>/dev/null || echo $n; done | \
  WORKERS=4 xargs -P 4 -I{} sh -c "ssh lenore mkdir fermion_primitives_runs/pipe/claimed/{} 2>/dev/null || exit 0; \
     python3 pipeline.py {} 600 12 >> log.txt 2>&1; \
     scp -q results/{}.txt $R/results/; scp -q qasm/{}.qasm $R/qasm/; scp -q esop/{}.best.pla $R/esop/; \
     echo {} >> local_done.txt"
echo LOCAL FINISHED >> log.txt
