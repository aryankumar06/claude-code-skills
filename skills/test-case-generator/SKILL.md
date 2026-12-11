---
name: test-case-generator
description: "Generate comprehensive test cases based on project code analysis. Use when writing unit tests, integration tests, edge case suites, or parameterized test coverage across programming languages."
---

# Test Case Generator

This skill enables systematic generation of test suites by analyzing repository structure, public interfaces, invariants, and failure boundaries.

## Core Workflow

1. **Analyze Project Structure**: Inspect existing modules, test runners, helpers, and conventions in the codebase.
2. **Identify Testable Units**: Map public functions, methods, API routes, state transitions, and UI interactions.
3. **Design Test Coverage**:
   - **Unit Tests**: Nominal inputs, boundaries, null/empty values, and error paths.
   - **Integration Tests**: Cross-module contracts and state persistence.
   - **Edge Cases**: Concurrency, overflow, malformed inputs, and permissions.
   - **Parameterized Cases**: Table-driven inputs covering variant branches without duplicating assertions.
4. **Implement Native Tests**: Write idiomatic tests matching the repository's active framework (`pytest`, `vitest`, `jest`, `node --test`, `flutter_test`, JUnit, etc.).
5. **Run & Verify**: Execute the test runner and confirm every test passes cleanly without skipped or relaxed assertions.

## Guidelines for Quality

- **Real Assertions**: Assert exact observable outputs and invariants; never mock away the unit under test.
- **Readability**: Use descriptive test names that explain the behavior and expected outcome.
- **Isolation**: Clean up temporary fixtures and never mutate shared global state across tests.
