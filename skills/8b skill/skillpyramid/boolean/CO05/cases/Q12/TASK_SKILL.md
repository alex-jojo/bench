# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on CODEOWNERS policy using priority conditions.

## Possible Strategies
1. Check if the path contains 'payments' directory immediately after sdk/src or sdk/tests (condition a)
2. Check if the path starts with sdk/tests (condition b)
3. Check if any directory component is 'generated' (condition c)
4. If none of the above, use the default rule

## Retrieved Lessons
- Paths with 'generated' directory (condition c) are owned by @example/core (CO-co05-h18)
- Paths starting with sdk/tests (condition b) are owned by @example/core (CO-co05-h08)
- Paths with 'models' directory (condition e) are owned by @example/sdk-tooling (CO-co05-h14)
- Paths with 'payments' directory (condition a) are owned by @example/payments (CO-co05-h04)

## Execution Checklist
- Check if path contains 'payments' directory immediately after sdk/src or sdk/tests (condition a)
- If not, check if path starts with sdk/tests (condition b)
- If not, check if any directory component is 'generated' (condition c)
- If none of the above, use default rule (typically @example/quality)

## Cautions
- Conditions are evaluated in priority order (a > b > c)
- Generated directory (condition c) takes precedence over models directory (condition e)
- Default case (no matching conditions) requires additional policy rules not explicitly defined in retrieved data
- Paths with 'models' directory (condition e) may override other conditions if they appear in the default rule

Current observations and environment feedback always override this skill.