from app.config import PROJECT_ROOT, SUPPORTED_EXTENSIONS, README_OUTPUT
from app.tools import scan_project
from app.agents import ReadmeAgent

def main():
    files = scan_project(PROJECT_ROOT, SUPPORTED_EXTENSIONS)
    agent = ReadmeAgent(files)
    readme_content = agent.generate_readme()

    with open(README_OUTPUT, "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("✅ README.md generated successfully!")

if __name__ == "__main__":
    main()
