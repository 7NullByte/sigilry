import sys
from .service import respond

if len(sys.argv) != 3:
    raise SystemExit("Usage: python -m forge 'preset=python&style=pill' badge.svg")
with open(sys.argv[2], "w", encoding="utf-8") as f:
    f.write(respond(sys.argv[1])[1])
