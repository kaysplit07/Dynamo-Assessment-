#!/bin/bash
# pytest is baked into the environment image (environment/Dockerfile).
# Report results as a CTRF report and a reward signal under /logs/verifier/.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
