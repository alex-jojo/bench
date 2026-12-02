# File Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Check if the path matches the payments directory pattern (a) 
2. Check for presence of generated/v2/models directories (c/d/e)
3. Check if the path starts with sdk/tests/ (b)
4. Default to @example/core if none of the above conditions are met

## Retrieved Lessons
- Prioritize condition a (payments directory) over other conditions
- Use condition c/d/e to identify core team ownership when generated/v2/models directories are present
- Condition b (sdk/tests/) takes precedence over the default

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, select @example/payments
- Check if any directory component is generated/v2/models → if yes, select @example/core
- Check if path starts with sdk/tests/ → if yes, select @example/quality
- If none of the above, select @example/core as default

## Cautions
- Conditions must be evaluated in strict order: a → c/d/e → b → default
- The presence of generated/v2/models in any directory level triggers core ownership unless overridden by a higher-priority condition
- Always verify the path against all conditions in order before selecting a team

Current observations and environment feedback always override this skill.