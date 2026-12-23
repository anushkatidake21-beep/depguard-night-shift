# main.py
# Orchestrates the DepGuard agents with checkpointing and logging.

import json
import logging
import time
from typing import Dict
from agents.scout import ScoutAgent
from agents.patcher import PatcherAgent
from agents.tester import TesterAgent
from agents.reporter import ReporterAgent

# Configure logging
logging.basicConfig(
    filename="logs/night_shift.log",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# State checkpoint file
STATE_FILE = "state.json"

# Load or initialize state
def load_state() -> Dict:
    try:
        with open(STATE_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {
            "pending_updates": [],
            "completed_updates": [],
            "failures": [],
            "recovery_events": []
        }

def save_state(state: Dict):
    with open(STATE_FILE, "w") as file:
        json.dump(state, file, indent=4)

def main():
    state = load_state()
    scout = ScoutAgent()
    patcher = PatcherAgent()
    tester = TesterAgent()
    reporter = ReporterAgent()

    if not state["pending_updates"]:
        logging.info("Scanning for outdated packages.")
        state["pending_updates"] = scout.run("sample_app/requirements.txt")
        save_state(state)

    for package, details in state["pending_updates"]:
        logging.info(f"Updating package: {package}")
        patcher.run(package)

        logging.info("Running tests.")
        if tester.run():
            state["completed_updates"].append(package)
        else:
            state["failures"].append(package)

        save_state(state)

    logging.info("Generating morning report.")
    reporter.generate_report(
        state["completed_updates"],
        state["failures"],
        state["recovery_events"]
    )

if __name__ == "__main__":
    try:
        while True:
            main()
            time.sleep(3600)  # Repeat hourly for overnight mode
    except KeyboardInterrupt:
        logging.info("Night Shift interrupted. Exiting gracefully.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")