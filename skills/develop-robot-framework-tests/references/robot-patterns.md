# Robot Framework Patterns

Read this reference when establishing a project structure or implementing web, API, or Python-library automation.

## Contents

1. Project layout
2. Suite and resource pattern
3. Web pattern
4. API pattern
5. Python keyword-library pattern
6. Reliability checklist

## 1. Project layout

Use the repository's layout when one exists. For a new project, start with:

```text
tests/                 # Executable suites grouped by capability
resources/             # Domain keywords, locators, and shared setup
libraries/             # Python keyword libraries
config/                # Non-secret environment variables or variable files
results/               # Generated output; normally ignored by version control
requirements.txt       # Python dependencies when no project manager exists
```

Keep secrets outside the tree and load them from environment variables.

## 2. Suite and resource pattern

```robotframework
*** Settings ***
Resource         ../resources/accounts.resource
Test Setup       Prepare Account Test
Test Teardown    Restore Account Test
Test Tags        accounts

*** Test Cases ***
Locked User Cannot Sign In
    Attempt Sign In    locked.user@example.test    %{TEST_PASSWORD}
    Sign In Should Fail With    Account locked
```

```robotframework
*** Keywords ***
Attempt Sign In
    [Arguments]    ${email}    ${password}
    Fill Email Field       ${email}
    Fill Password Field    ${password}
    Submit Sign In
```

Keep assertions visible in the test or in clearly named assertion keywords. Avoid generic names such as `Do Action` or `Check Result`.

## 3. Web pattern

- Reuse the browser library already selected by the project.
- Centralize selectors by page or component, not in test cases.
- Wait for the state the user observes: visible, enabled, URL changed, request completed, or text updated.
- Capture screenshots or traces on failure when the existing runner supports them.
- Isolate session setup and cleanup. Do not make one test depend on another test's browser state.

Example using Browser-style keywords:

```robotframework
*** Keywords ***
Open Sign In Page
    New Page    ${BASE_URL}/signin
    Get Element    role=heading[name="Sign in"]

Submit Credentials
    [Arguments]    ${email}    ${password}
    Fill Text    id=email       ${email}
    Fill Text    id=password    ${password}
    Click        role=button[name="Sign in"]
```

Adapt keyword names and selector syntax to the installed library.

## 4. API pattern

- Create a session or client in setup and pass authentication through headers sourced from the environment.
- Assert status, contract-critical fields, and business invariants. Do not rely only on status codes.
- Generate unique test data and clean it up when the API allows it.
- Log sanitized request and response details on failure.

```robotframework
*** Keywords ***
Create Customer Through API
    [Arguments]    ${payload}
    ${response}=    POST On Session    api    /customers    json=${payload}    expected_status=201
    Dictionary Should Contain Key    ${response.json()}    id
    RETURN    ${response.json()}
```

## 5. Python keyword-library pattern

Use Python for complex parsing, reusable clients, algorithms, or integrations that become hard to read in Robot syntax.

```python
from robot.api.deco import keyword, library


@library(scope="SUITE")
class ProjectKeywords:
    @keyword("Normalize Identifier")
    def normalize_identifier(self, value: str) -> str:
        normalized = "".join(character for character in value if character.isalnum())
        if not normalized:
            raise ValueError("Identifier must contain at least one letter or digit")
        return normalized.lower()
```

Raise informative exceptions instead of returning ambiguous false-like values. Keep external I/O explicit and mockable.

## 6. Reliability checklist

- Test behavior, not implementation details.
- Make test data unique and reproducible.
- Bound every wait and retry.
- Keep assertions specific enough to explain failures.
- Use setup and teardown that remain safe after partial failure.
- Avoid shared mutable state across parallel tests.
- Confirm tag filters select the intended tests.
- Inspect `output.xml`, not only console text, when reporting results.

