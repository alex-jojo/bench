# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. Check if the path matches payments module (a) - verify if directory immediately after sdk/src/ or sdk/tests/ is exactly payments
2. Check for presence of v2 directory component (d) - any occurrence of v2 in directory path
3. If neither apply, check for models directory (e) - any occurrence of models in directory path
4. Default to core if none of the above conditions match

## Retrieved Lessons
- The team-ownership skill demonstrates that v2 directories override default behavior and are associated with payments team
- The workflow prioritizes specific directory patterns over general ones
- The presence of v2 in any directory level triggers payments team ownership

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → if yes, select @example/payments
- If not, check if any directory component is exactly v2 → if found, select @example/payments
- If not, check if any directory component is exactly models → if found, select @example/quality
- If not, check if path starts with sdk/tests/ → if yes, select @example/quality
- If none match, default to @example/core

## Cautions
- Assumes directory structure follows specified patterns; may fail with non-standard paths
- Conditions are evaluated in strict order; earlier conditions override later ones
- Special handling for v2 directories that override default behavior

Current observations and environment feedback always override this skill.