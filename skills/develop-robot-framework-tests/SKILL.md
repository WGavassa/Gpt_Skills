---
name: develop-robot-framework-tests
description: Develop, refactor, debug, and execute automated tests with Python and Robot Framework. Use when Codex needs to create or maintain .robot suites, .resource files, Python keyword libraries, variables, fixtures, tags, web or API automation, Robot Framework configuration, CI integration, or diagnose failed Robot Framework runs.
---

# Develop Robot Framework Tests

Create maintainable Robot Framework automation that follows the repository's conventions and produces verifiable execution evidence.

## Follow the workflow

### 1. Inspect before changing

- Discover existing `.robot`, `.resource`, Python, dependency, configuration, and CI files with `rg --files`.
- Read the nearest project instructions and representative suites, resources, libraries, and fixtures.
- Identify the system under test, test layer, runner command, installed libraries, naming style, tag scheme, result directory, and secret-management approach.
- Preserve the established architecture. Do not introduce a competing framework or switch browser libraries without an explicit reason.
- If the user requests only a review or diagnosis, inspect and report without modifying files.

### 2. Design useful coverage

- Translate each requirement into observable scenarios and expected outcomes.
- Prioritize a small happy path, important negative cases, boundaries, authorization rules, and regression risks.
- Keep tests independent and deterministic. Put shared setup in suite or test setup only when it reduces duplication without hiding behavior.
- Separate test intent from implementation details: suites describe behavior; resource files expose domain keywords; Python libraries handle logic that is awkward in Robot syntax.

### 3. Select the implementation path

- For an existing project, extend its current layout, dependencies, and execution commands.
- For a new project, run `scripts/init_robot_project.py` relative to this `SKILL.md`:

```text
python <skill-directory>/scripts/init_robot_project.py --output <project-directory> --kind generic|web|api
```

- The scaffold refuses to overwrite existing files. Inspect its output, then replace the smoke example with requirements-based tests.
- Read [references/robot-patterns.md](references/robot-patterns.md) before creating a new architecture or adding web, API, or Python keyword-library patterns.

### 4. Implement maintainable tests

- Use one action or assertion per keyword when it improves failure diagnosis; avoid keywords that conceal entire business flows.
- Prefer business-readable keyword names and explicit arguments over embedded magic values.
- Store reusable locators, endpoints, and domain actions in resource files. Keep secrets in environment variables or the project's secret store.
- Use resilient selectors such as roles, accessible names, test IDs, or stable attributes. Avoid brittle absolute XPath and layout-dependent CSS.
- Replace fixed sleeps with state-based waits, polling, or bounded retries. Never add an unbounded retry.
- Use templates only for scenarios that share the same workflow and assertions.
- Add tags that match the project's conventions and support targeted execution.
- In Python keyword libraries, use type hints, small public functions, clear exceptions, and Robot Framework decorators when they improve keyword names or scope.
- Do not log tokens, passwords, personal data, or full sensitive payloads.

### 5. Manage dependencies deliberately

- Reuse the dependency mechanism already present, such as `pyproject.toml`, `requirements.txt`, or a lock file.
- Add only libraries required by the chosen test layer. Keep existing version constraints unless compatibility evidence requires a change.
- For browser tests, continue with `Browser` or `SeleniumLibrary` according to the repository. For HTTP tests, reuse `RequestsLibrary` or the existing client abstraction.
- Do not install packages or initialize browsers unless execution requires it and the action is authorized.

### 6. Verify in increasing scope

1. Run the narrowest relevant syntax or dry-run check, normally `robot --dryrun` against the changed suite.
2. Run the changed test or tag selection.
3. Run the broader affected suite when practical.
4. Inspect the command exit code and Robot's `output.xml`; use `log.html` and `report.html` to diagnose failures.
5. Distinguish product defects, test defects, environment failures, and missing dependencies. Do not weaken assertions merely to make a test pass.

If execution is impossible, state the exact missing dependency, credential, service, browser, test data, or environment condition. Never claim tests passed without a successful run.

### 7. Hand off the result

- Summarize changed files and covered behaviors.
- Report exact commands and pass/fail/skip totals.
- Identify residual risks, untested paths, and any environment assumptions.
- Link generated Robot logs or reports when they are useful and available.

