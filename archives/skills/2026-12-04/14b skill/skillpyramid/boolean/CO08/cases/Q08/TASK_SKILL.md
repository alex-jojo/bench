# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file based on its path in the repository using precedence rules for directory patterns.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership using precedence rules and directory depth analysis:
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check for `generated`, `models`, or `v2` directories at any depth (conditions c/d/e)
3. Check if path starts with `sdk/tests/` (condition b)

## Retrieved Lessons
- **payments-module-generated-models-to-quality**: Files in payments module with `generated`/`models` directories (excluding `.py`) map to `@example/quality` when in test paths.
- **hierarchical-path-team-assignment**: Condition a (immediate `payments` directory after `sdk/src`/`tests`) takes precedence over other conditions.
- **CO-co08-h10/CO-co08-h13**: When condition a is true (e.g., `sdk/src/payments/`), other conditions like `generated`/`models` are irrelevant for team assignment.

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/generated/models/refund.ts`
2. Check condition a: Path starts with `sdk/src/payments/` → **True**
3. Since condition a is true, ignore other conditions (b, c/d/e) per precedence rules
4. File extension is `.ts` (not `.py`) → Does not affect condition a
5. Assign to `@example/payments` as per condition a

## Cautions
- Condition a (immediate `payments` directory) always takes precedence over conditions b, c, d, e
- `generated`/`models` directories at any depth are irrelevant if condition a is true
- File type (`.ts` vs `.py`) only affects assignments when condition a is false

Current observations and environment feedback always override this skill.