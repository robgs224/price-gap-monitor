import subprocess
import sys
import time
from datetime import datetime

while True:
    print("\nChecking at", datetime.now().strftime("%b %d %I:%M %p"))
    subprocess.run([sys.executable, "first_pull.py"])
    print("Next check in 15 minutes. Press Ctrl+C to stop.")
    time.sleep(15 * 60)