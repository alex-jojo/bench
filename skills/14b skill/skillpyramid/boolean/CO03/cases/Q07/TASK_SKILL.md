# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
1. **Payments Module Check**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` immediately.
2. **Test File Evaluation**: If the path starts with `sdk/tests/` but not under `payments`, check for `generated`, `v2`, or `models` directories **and** `.py` files. If found, assign `@example/sdk-tooling`; otherwise, assign `@example/quality`.
3. **Generated/Model Files Check**: If any directory contains `generated`, `v2`, or `models` **and** the file ends with `.py`, assign `@example/sdk-tooling`.
4. **Default Assignment**: If none of the above conditions are met, assign `@example/core`.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize module-specific conditions first (e.g., `payments` directory immediately after `sdk/src/` or `sdk/tests/`).
- **ordered-path-team-assignment**: Use sequential condition evaluation (a > b > c/d/e/f).
- **CO-co03-h11**: Test files with `generated`, `v2`, or `models` directories may be assigned to `@example/sdk-tooling`, but only if condition a is not met.
- **CO-co03-h14**: Condition a (immediate `payments` directory) takes precedence over other conditions like `generated` or `models`.

## Execution Checklist
1. **Check for Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes: Assign `@example/payments` immediately.
2. **Check for Condition b**: Does the path start with `sdk/tests/` but not under `payments`?
   - If yes: Check for `generated`, `v2`, or `models` directories **and** `.py` file.
     - If both are true: Assign `@example/sdk-tooling`.
     - If not: Assign `@example/quality`.
3. **Check for Conditions c/d/e and f**: Are there any `generated`, `v2`, or `models` directories **and** a `.py` file?
   - If yes: Assign `@example/sdk-tooling`.
4. **Default**: If none of the above: Assign `@example/core`.

## Cautions
- Conditions are evaluated in strict order: **a > b > c/d/e/f**.
- `@example/payments` takes precedence over all other conditions when applicable.
- `generated`, `v2`, and `models` directories only influence assignments when combined with `.py` files.
- Default to `@example/core` only when no other conditions are met.

Current observations and environment feedback always override this skill.