"""Starts the PingBox bridge without a console window"""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
# No console: send all output to a log file, recreated at each start.
sys.stdout = sys.stderr = open(here / "pingbox_rgb.log", "w", encoding="utf-8", buffering=1)
sys.path.insert(0, str(here))

import pingbox_rgb

pingbox_rgb.main()