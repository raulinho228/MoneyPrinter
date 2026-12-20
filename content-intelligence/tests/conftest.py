import sys
from pathlib import Path

KB = Path(__file__).resolve().parent.parent
if str(KB) not in sys.path:
    sys.path.insert(0, str(KB))
