# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path in the `sdk` directory based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c|d|e) to select the appropriate team label. Prioritize condition a (payments directory) first, then check for test paths (b), then generated/v2/models directories combined with .py files (c|d|e + f), with a default fallback.

## Retrieved Lessons
- **path-to-team-assignment-rules**: Provides the foundational logic for mapping path components to team labels, including precedence rules and condition checks.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - If yes → Assign `@example/payments`.
   - If no → Proceed to next check.
   
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → Check if any directory component is `generated`, `v2`, or `models` **and** the file ends with `.py`.
     - If yes → Assign `@example/sdk-tooling`.
     - If no → Assign `@example/quality`.
   - If no → Proceed to next check.

3. **Check conditions c|d|e + f**: Does the path contain any directory component `generated`, `v2`, or `models` (at any depth) **and** does the file end with `.py`?
   - If yes → Assign `@example/sdk-tooling`.
   - If no → Proceed to default.

4. **Default**: Assign `@example/core`.

## Cautions
- `@example/payments` takes precedence over all other conditions. Ensure this is checked first.
- The presence of `generated`, `v2`, or `models` directories **combined with** a `.py` file overrides other rules.
- For `sdk/tests/` paths, the default is `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.
- The file extension (`.ts` in this case) affects condition 3 evaluation. Only `.py` files trigger the `@example/sdk-tooling` assignment when combined with `generated`, `v2`, or `models`.

Current observations and environment feedback always override this skill.