# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` based on hierarchical path evaluation rules, prioritizing `payments` directories, then `generated`, `v2`, or `models` directories, then `sdk/tests/` paths, and defaulting to `@example/core`.

## Possible Strategies
Evaluate the file path against the following prioritized conditions:
1. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. If the path contains any `generated`, `v2`, or `models` directories (at any depth), assign to `@example/sdk-tooling`.
3. If the path starts with `sdk/tests/` but does not meet the above conditions, assign to `@example/quality`.
4. Default to `@example/core` if none of the above conditions are met.

## Retrieved Lessons
- **CO-co05-h18**: Hierarchical path evaluation prioritizes `payments` directories, followed by `generated`, `v2`, or `models` directories, and finally `sdk/tests/` paths.
- **CO-co05-h09**: Test paths containing `generated` or `v2` directories are assigned to `@example/sdk-tooling` if they do not start with `payments`.
- **CO-co05-h03**: Test files with `generated`, `v2`, or `models` directories are assigned to `@example/quality` if they do not meet higher-priority conditions.

## Execution Checklist
1. **Check for payments directory**: Verify if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
   - If true, assign `@example/payments`.
2. **Check for generated/v2/models directories**: Look for any directory component (at any depth) matching `generated`, `v2`, or `models`.
   - If true, assign `@example/sdk-tooling`.
3. **Check for test path**: Verify if the path starts with `sdk/tests/`.
   - If true, assign `@example/quality`.
4. **Default assignment**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure that `generated`, `v2`, or `models` directories are checked at any depth, not just the immediate parent.
- The presence of `payments` directories overrides all other conditions.
- Test paths (`sdk/tests/`) are only considered if they do not contain `generated`, `v2`, or `models` directories.

Current observations and environment feedback always override this skill.