#
#!/bin/bash
#!/bin/bash
set -uo pipefail

if pytest /tests/test_outputs.py --ctrf=/app/ctrf.json -rA; then
    echo "1" > /app/reward.txt
else
    echo "0" > /app/reward.txt
fi