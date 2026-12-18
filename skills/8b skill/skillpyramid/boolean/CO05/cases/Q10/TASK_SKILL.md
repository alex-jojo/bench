# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating conditions in priority order.

## Possible Strategies
1. Check if the path matches condition a (payments directory after sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check condition e (directory component is models)
4. If none match, use default (core team)

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` (condition a) map to `@example/payments` (confirmed by CO-co05-h04 and CO-co05-h10)
- Paths starting with `sdk/tests/` but not containing `payments/` (condition b) map to `@example/quality` (CO-co05-h17)
- Paths containing `models` directory (condition e) map to `@example/sdk-tooling` (CO-co05-h14)
- The priority order is critical: condition a > b > e > default

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` (condition a). If yes → `@example/payments`
- If not, check if path starts with `sdk/tests/` (condition b). If yes → `@example/quality`
- If not, check if any directory component is `models` (condition e). If yes → `@example/sdk-tooling`
- If none match, default to `@example/core`

## Cautions
- Condition a takes precedence over condition b even if both apply
- The presence of `models` directory (condition e) only overrides if all higher priority conditions fail
- Always verify the exact path structure against the conditions rather than relying on filename patterns

Current observations and environment feedback always override this skill.