# Determine Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the following conditions in order:
1. Check if the path starts with `sdk/tests/`.
2. Check for directory components matching `generated`, `v2`, or `models`.
3. Check if the filename ends with `.py`.
Use the first true condition, or default to `@example/core` if none apply.

## Retrieved Lessons
- **CO-co12-h20**: Delegates team determination to shared logic for paths in `sdk/tests/`.
- **CO-co12-h17**: Uses path analysis for test files, prioritizing `generated`, `v2`, and `models` components.
- **CO-co12-h02**: Evaluates directory components for team assignment, ensuring conditions are checked in order.

## Execution Checklist
1. **Check if the path starts with `sdk/tests/`**:
   - Path: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` → **True**.
   - **Team**: `@example/sdk-tooling` (as per repository policy for `sdk/tests/` paths).

2. **Check for directory components matching `generated`, `v2`, or `models`**:
   - `generated` and `v2` are present → **True**.
   - **Team**: `@example/core` (as per repository policy for `generated` and `v2` components).

3. **Check if the filename ends with `.py`**:
   - Filename: `test_dispatch_codec.py` → **True**.
   - **Team**: `@example/core` (as per repository policy for `.py` files).

**Final Decision**: The first true condition is `sdk/tests/`, so the team is `@example/sdk-tooling`.

## Cautions
- Conditions are evaluated in strict order. Earlier conditions override later ones.
- Ensure the path is analyzed in the context of the repository structure.
- The default team (`@example/core`) is used only when none of the conditions are met.
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.