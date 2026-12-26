# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path matches condition a (payments directory in sdk/src or sdk/tests)
2. Check if the path matches condition b (starts with sdk/tests/)
3. Check if the path contains generated/v2/models directories (any depth)
4. Default to core if all conditions fail

## Retrieved Lessons
- CO-co10-h04: Handle generated/v2/models directories when higher-priority conditions fail
- CO-co10-h07: Delegates payments directory paths to shared logic
- CO-co10-h05: Handles sdk/tests/ paths with condition b

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
- If none of the above, default to `@example/core`

## Cautions
- Assumes CODEOWNERS policy structure; may need updates with repository changes
- Conditions are evaluated in order (a > b > c/d/e)
- The filename extension (.py) is not part of the condition evaluation
- Paths with nested `payments` directories may require special handling

Current observations and environment feedback always override this skill.