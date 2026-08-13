#!/usr/bin/env python3
"""Create a minimal Robot Framework project without overwriting files."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


COMMON_RESOURCE = """*** Keywords ***
Log Test Context
    [Arguments]    ${message}
    Log    ${message}
"""

SMOKE_SUITE = """*** Settings ***
Documentation    Verify that the Robot Framework scaffold is executable.
Resource         ../resources/common.resource

*** Test Cases ***
Automation Scaffold Is Ready
    [Tags]    smoke
    Log Test Context    Replace this smoke case with a requirement-based test.
    Should Be Equal    Robot Framework    Robot Framework
"""

PYTHON_LIBRARY = '''"""Project-specific Robot Framework keywords."""

from robot.api.deco import keyword, library


@library(scope="SUITE")
class ProjectKeywords:
    @keyword("Normalize Identifier")
    def normalize_identifier(self, value: str) -> str:
        """Return a lowercase alphanumeric identifier."""
        normalized = "".join(character for character in value if character.isalnum())
        if not normalized:
            raise ValueError("Identifier must contain at least one letter or digit")
        return normalized.lower()
'''

WEB_RESOURCE = """*** Settings ***
Library    Browser

*** Keywords ***
Open Application
    [Arguments]    ${base_url}
    New Browser    chromium    headless=True
    New Context
    New Page       ${base_url}
"""

API_RESOURCE = """*** Settings ***
Library    RequestsLibrary

*** Keywords ***
Create API Client
    [Arguments]    ${base_url}    ${headers}=${EMPTY}
    Create Session    api    ${base_url}    headers=${headers}
"""


def build_files(kind: str) -> dict[str, str]:
    dependencies = ["robotframework"]
    files = {
        ".gitignore": "results/\n__pycache__/\n*.py[cod]\n.venv/\n",
        "requirements.txt": "robotframework\n",
        "tests/smoke.robot": SMOKE_SUITE,
        "resources/common.resource": COMMON_RESOURCE,
        "libraries/project_keywords.py": PYTHON_LIBRARY,
    }

    if kind == "web":
        dependencies.append("robotframework-browser")
        files["resources/web.resource"] = WEB_RESOURCE
    elif kind == "api":
        dependencies.append("robotframework-requests")
        files["resources/api.resource"] = API_RESOURCE

    files["requirements.txt"] = "\n".join(dependencies) + "\n"
    return files


def create_project(output: Path, kind: str) -> list[Path]:
    files = build_files(kind)
    conflicts = [output / relative for relative in files if (output / relative).exists()]
    if conflicts:
        rendered = "\n".join(f"  - {path}" for path in conflicts)
        raise FileExistsError(f"Refusing to overwrite existing files:\n{rendered}")

    created: list[Path] = []
    for relative, content in files.items():
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        created.append(target)
    return created


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a minimal Robot Framework project without overwriting files."
    )
    parser.add_argument("--output", required=True, type=Path, help="Target project directory")
    parser.add_argument(
        "--kind",
        choices=("generic", "web", "api"),
        default="generic",
        help="Optional test-layer scaffold",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output = args.output.expanduser().resolve()
    try:
        created = create_project(output, args.kind)
    except FileExistsError as error:
        print(error, file=sys.stderr)
        return 2

    print(f"Created {len(created)} files in {output}")
    for path in created:
        print(f"  - {path.relative_to(output)}")
    print("Next: install requirements and replace the smoke case with real scenarios.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

