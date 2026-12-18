from src.backend import start
import uvicorn 
import subprocess 
import time
import sys
import argparse

GREEN = "\x1b[32m"
YELLOW = "\x1b[33m"
RED = "\x1b[31m"
RESET = "\x1b[0m"

parser = argparse.ArgumentParser(description="Run the application.")

parser.add_argument("--port",type=int,default=8000,help="port number (default 8000)")
parser.add_argument("--correct",action="store_true",help="correction+ (default false)")

args = parser.parse_args()


server_process = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "src.frontend.server:app", "--host", "0.0.0.0", "--port", f"{args.port}"]
)

try: 
    print(f"{GREEN}INFO{RESET}:     Server starting up...")
    time.sleep(2)
    if args.correct:
        print(f"{GREEN}INFO{RESET}:     Correction Enabled")
        start.start(to_correct=True)
    else: 

        start.start(to_correct=False)
 
except KeyboardInterrupt:
    server_process.terminate()
    print("Quitting...")
