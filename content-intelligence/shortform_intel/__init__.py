"""Short-form content intelligence toolkit.

Standard-library only. Run ``python -m shortform_intel --help`` from the
``content-intelligence`` directory.
"""

from pathlib import Path

__version__ = "1.0.0"

#: Root of the knowledge base (the ``content-intelligence`` directory).
KB_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = KB_ROOT / "data"
