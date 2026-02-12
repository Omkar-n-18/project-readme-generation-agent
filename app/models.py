class ProjectSummary:
    def __init__(self, files):
        self.files = files

    def analyze(self):
        summary = []

        for path, content in self.files.items():
            if not content.strip():
                summary.append(f"- `{path}` (empty file)")
            else:
                lines = content.count("\n") + 1
                summary.append(f"- `{path}` ({lines} lines)")

        return summary
