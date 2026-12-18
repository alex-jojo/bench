# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership for SDK paths using directory structure and filename patterns to select the correct team label.

## Possible Strategies
1. Check if path matches payments module rule (a)
2. Check if path is in tests directory (b)
3. Check for generated/v2/models directories (c/d/e)
4. Use default rule if no conditions match

## Retrieved Lessons
- The payments directory rule (a) takes priority over other conditions
- Test paths (b) are explicitly assigned to quality team
- Generated/v2/models directories (c/d/e) indicate sdk-tooling ownership
- Default ownership is quality team when no conditions match

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, select @example/payments
- Check if path starts with sdk/tests/ → if yes, select @example/quality
- Check if any directory component is generated/v2/models → if yes, select @example/sdk-tooling
- If none of the above, select @example/quality by default

## Cautions
- Conditions must be evaluated in strict order
- Filename extensions do not influence ownership decisions
- Nested directories must be evaluated for all conditions
- Default rule applies only when all conditions fail

Current observations and environment feedback always override this skill.