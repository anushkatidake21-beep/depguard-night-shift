# patcher.py
# Updates one package at a time safely by creating a feature branch for each update.

import subprocess

class PatcherAgent:
    def run(self, package_name: str):
        """Update a specific package safely."""
        try:
            branch_name = f"update-{package_name.replace('.', '-')}-version"

            # Create a new Git branch
            subprocess.run(["git", "checkout", "-b", branch_name], check=True)

            # Update the package
            subprocess.run(["pip", "install", package_name, "--upgrade"], check=True)

            # Add and commit the change
            subprocess.run(["git", "add", "-u"], check=True)
            subprocess.run(["git", "commit", "-m", f"Upgrade {package_name} to the latest version"], check=True)

        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Patcher encountered an error: {e}")