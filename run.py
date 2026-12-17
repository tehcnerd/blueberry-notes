from src.backend import main 
import uvicorn 
import subprocess 
import time
import sys


server_process = subprocess.Popen(
    [sys.executable, "-m", "uvicorn", "src.frontend.server:app", "--host", "0.0.0.0", "--port", "8000"]
)

try: 
    print("Server starting up...")
    time.sleep(2)
    main.run()
 
except Exception as e:
    print(e)
