# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on directory structure and naming conventions

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and combined c/d/e) to determine team ownership, prioritizing direct module matches before broader patterns

## Retrieved Lessons
- CO-co04-h10: File path analysis for team ownership determination shows that paths starting with `sdk/tests/payments/` map to `@example/payments` regardless of deeper directories
- CO-co04-h09: Path-to-team mapping using directory patterns confirms `sdk/tests/payments/` paths map to `@example/payments`
- CO-co04-h19: File ownership assignment based on path components shows that condition a (payments module) takes precedence over other conditions

## Execution Checklist
1. Split the path on `/` and identify the directory immediately after `sdk/src/` or `sdk/tests/`
2. Check if this directory is exactly `payments` (condition a)
   - If true, assign `@example/payments` regardless of deeper directories
3. If condition a is false, check if path starts with `sdk/tests/` (condition b)
   - If true, consider further checks but note this is lower priority than condition a
4. If neither a nor b apply, check for presence of `generated`, `v2`, or `models` in any directory depth (conditions c/d/e)
   - These are only evaluated when condition a is false
5. Default to `@example/core` if none of the above apply

## Cautions
- Ensure condition evaluation order is strictly maintained (a → b → c/d/e → default)
- Verify that generated/v2/models patterns are checked only when condition a fails
- Confirm that filename extensions (.py) are not the sole determinant of team assignment

Current observations and environment feedback always override this skill.