# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve code ownership for SDK files using a priority-based hierarchy of path patterns.

## Possible Strategies
Apply the priority-based path evaluation rules in sequence:
1. Check if the immediate subdirectory of `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. If none apply, use the default label

## Retrieved Lessons
- CO-co11-h08: Priority-based mapping for payments directories takes precedence over other conditions
- CO-co11-h12: Paths starting with `sdk/tests/payments/` are explicitly assigned to @example/payments regardless of deeper directories
- CO-co11-h11: Generated/models directories in test paths map to @example/sdk-tooling only when condition a is false

## Execution Checklist
1. Split path into components: `["sdk", "tests", "payments", "v1", "generated", "models", "test_refund.py"]`
2. Check condition a: The directory immediately after `sdk/tests/` is `payments` ✅
3. Apply condition a: Assign to `@example/payments` (overrides all other conditions)
4. Verify no deeper directories named `payments` (none exist in this path)
5. Confirm filename extension is `.py` but this is irrelevant under condition a

## Cautions
- Later directory components named "payments" are ignored
- Generated/models directories may indicate test infrastructure but are only relevant when condition a is false
- Python files (.py) may indicate test files but are only relevant when condition a is false

Current observations and environment feedback always override this skill.