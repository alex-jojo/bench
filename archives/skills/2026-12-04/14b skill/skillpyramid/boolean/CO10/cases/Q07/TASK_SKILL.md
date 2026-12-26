# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into code-ownership teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) using hierarchical conditions.

## Possible Strategies
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, evaluate further:
   - If it contains `generated`, `v2`, or `models` (at any depth) **and** ends with `.py`, assign to `@example/sdk-tooling`.
   - Otherwise, assign to `@example/quality`.
3. **Check condition c/d/e + f**: If the path contains `generated`, `v2`, or `models` (at any depth) **and** ends with `.py`, assign to `@example/sdk-tooling`.
4. **Default**: If none apply, assign to `@example/core`.

## Retrieved Lessons
- **path-to-team-assignment-rules**: 
  - `@example/payments` takes precedence when the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments`.
  - `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
  - `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.

## Execution Checklist
1. **Parse the file path**: Split on `/` to identify components.
2. **Check condition a**:
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
3. **Check condition b**:
   - If the path starts with `sdk/tests/`, proceed to check for `generated`, `v2`, or `models` directories (at any depth) **and** a `.py` extension.
   - If both are true, assign to `@example/sdk-tooling`.
   - If only `sdk/tests/` is true, assign to `@example/quality`.
4. **Check condition c/d/e + f**:
   - If the path contains `generated`, `v2`, or `models` (at any depth) **and** ends with `.py`, assign to `@example/sdk-tooling`.
5. **Default**:
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- **Condition order matters**: `@example/payments` must be checked first, as it overrides all other conditions.
- **File extension sensitivity**: `.py` is case-sensitive; `.ts` or other extensions do not trigger `@example/sdk-tooling`.
- **Depth of directories**: `generated`, `v2`, or `models` can appear at any depth in the path, not just the immediate parent directory.
- **Avoid false positives**: Ensure that `@example/sdk-tooling` is only assigned when both a directory component (`generated`, `v2`, or `models`) and a `.py` file are present.

Current observations and environment feedback always override this skill.