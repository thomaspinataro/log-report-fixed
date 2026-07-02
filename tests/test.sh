#!/bin/bash
set -u

mkdir -p /logs/verifier
python3 -m pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -rA
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

if [ ! -s /logs/verifier/ctrf.json ]; then
  cat > /logs/verifier/ctrf.json <<'JSON'
{"reportFormat":"CTRF","specVersion":"0.0.0","generatedBy":"pytest","results":{"tool":{"name":"pytest"},"summary":{"tests":0,"passed":0,"failed":1,"pending":0,"skipped":0,"other":0},"tests":[]}}
JSON
fi

exit 0
