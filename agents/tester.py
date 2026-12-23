# tester.py
# Runs pytest tests after each update. Rolls back changes if tests fail.

import subprocess

class TesterAgent:
    def run(self) -> bool:
        """Run tests and rollback if tests fail."""
        try:
            result = subprocess.run(["pytest"], check=False)

            if result.returncode != 0:
                subprocess.run(["git", "checkout", "HEAD~1"], check=True)
                print("[INFO] Tests failed. Changes rolled back.")
                return False

            print("[INFO] Tests passed.")
            return True

        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Tester encountered an error: {e}")
            return False