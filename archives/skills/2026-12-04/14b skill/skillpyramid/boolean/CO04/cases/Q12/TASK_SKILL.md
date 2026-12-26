# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership label for a file path based on CODEOWNERS policy rules.

## Possible Strategies
Evaluate path patterns in order of priority: check for direct payments directory, then test directories, then generated/models/v2 patterns, defaulting to core team.

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, ignoring deeper directories.
- **CO-co04-h09**: Confirms paths starting with `sdk/tests/payments/` map to `@example/payments` even with deeper `v2`/`generated` directories.
- **CO-co04-h11**: Emphasizes that condition a (payments directory) takes precedence over other conditions like `v2` or `generated`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes: Assign `@example/payments` immediately.
   - If no: Proceed to next condition.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes: Assign `@example/quality` (per inferred rules from CO-co04-h19).
   - If no: Proceed to next condition.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes: Assign `@example/sdk-tooling` (per CO-co04-h17).
   - If no: Default to `@example/core`.

## Cautions
- Strict evaluation order: Later conditions must not override earlier matches.
- Generated/models/v2 patterns only apply when no higher priority condition matches.
- File extensions (e.g., `.py`) are irrelevant if condition a is satisfied.

Current observations and environment feedback always override this skill.