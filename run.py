import subprocess
import sys
import time
import uvicorn

if __name__ == "__main__" :
    uvicorn.run("backend.app:app", host = "0.0.0.0", port = 8000, reload = True)

backend = subprocess.Popen(
    [
        sys.executable,
        "-m",
        "uvicorn",
        "backend.app:app"
    ]
)

time.sleep(2)

import model.MainWindow as MainWindow