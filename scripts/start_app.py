import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "movies_balanced_cleaned.json"
)

APP_URL = "http://127.0.0.1:5000"
HEALTH_URL = f"{APP_URL}/health"
STARTUP_TIMEOUT = 60


def main():
    if not DATASET_PATH.is_file():
        print("The cleaned movie dataset was not found.")
        print(f"Expected location: {DATASET_PATH}")
        print("\nPlease follow the dataset generation instructions in README.md.")
        input("\nPress Enter to exit...")
        return

    print("Starting The Media Atlas...")
    print("Waiting for the Flask server to become ready...")

    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "flask",
            "--app",
            "run:app",
            "run",
            "--host=127.0.0.1",
            "--port=5000",
            "--no-reload",
            "--no-debugger",
        ],
        cwd=PROJECT_ROOT,
    )

    try:
        deadline = time.monotonic() + STARTUP_TIMEOUT

        while time.monotonic() < deadline:
            if process.poll() is not None:
                print("\nThe Flask server stopped unexpectedly.")
                print("Check the error messages above.")
                input("\nPress Enter to exit...")
                return

            try:
                with urllib.request.urlopen(HEALTH_URL, timeout=2) as response:
                    if response.status == 200:
                        print("\nThe Media Atlas is ready.")
                        print(f"Opening {APP_URL}")
                        webbrowser.open(APP_URL)
                        print("\nKeep this window open while using the application.")
                        print("Press Ctrl+C to stop the server.")
                        process.wait()
                        return

            except (urllib.error.URLError, TimeoutError, OSError):
                time.sleep(1)

        print("\nThe server did not become ready within the expected time.")
        print("Check the error messages above.")

    except KeyboardInterrupt:
        print("\nStopping The Media Atlas...")

    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


if __name__ == "__main__":
    main()
