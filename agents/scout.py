# scout.py
# Scans a requirements.txt file and lists outdated dependencies.

from typing import List, Tuple
import subprocess

class ScoutAgent:
    def run(self, file_path: str) -> List[Tuple[str, str]]:
        """Scan the given requirements.txt file for outdated packages."""
        outdated_packages = []
        try:
            with open(file_path, 'r') as file:
                packages = file.readlines()

            for package in packages:
                package = package.strip()
                if package:
                    result = subprocess.run(
                        ["pip", "install", f"{package}", "--upgrade", "--dry-run"],
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True,
                        check=False
                    )
                    if "would upgrade" in result.stdout:
                        details = result.stdout.split("would upgrade")[-1].strip()
                        outdated_packages.append((package, details))

        except Exception as e:
            print(f"[ERROR] Scout encountered an error: {e}")

        return outdated_packages
