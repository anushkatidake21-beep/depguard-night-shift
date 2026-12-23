# reporter.py
# Generates a markdown file summarizing the updates and results.

from datetime import datetime

class ReporterAgent:
    def generate_report(self, updates: list, failures: list, recovery_events: list):
        """Generate a markdown report."""
        try:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open("morning_report.md", "w") as report:
                report.write(f"# Morning Report\n\n")
                report.write(f"## Timestamp: {timestamp}\n\n")
                report.write(f"## Updates\n\n")
                for update in updates:
                    report.write(f"- {update}\n")

                report.write(f"\n## Failures\n\n")
                for failure in failures:
                    report.write(f"- {failure}\n")

                report.write(f"\n## Recovery Events\n\n")
                for event in recovery_events:
                    report.write(f"- {event}\n")

        except Exception as e:
            print(f"[ERROR] Reporter encountered an error: {e}")