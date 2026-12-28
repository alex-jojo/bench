# determine-file-ownership-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path in the SDK source directory based on directory structure and naming conventions.

## Possible Strategies
1. Check if the path starts with "sdk/src/payments/" (condition a)
2. If not, check if any directory component is "generated" (condition c)
3. If not, check if any directory component is "models" (condition e)
4. If none match, default to "@example/core"

## Retrieved Lessons
- Condition a takes precedence over generated/v2/models directories
- Payments module files in sdk/src/payments/ directory are assigned to @example/payments
- Generated directories override condition a when present
- Models directories are checked only if a and c are not met

## Execution Checklist
- [Check] Does the path start with "sdk/src/payments/"? 
   - If yes: Assign "@example/payments"
- [Check] Does the path contain "generated" in any directory component? 
   - If yes: Assign "@example/sdk-tooling"
- [Check] Does the path contain "models" in any directory component? 
   - If yes: Assign "@example/core"
- [Default] If none of the above: Assign "@example/core"

## Cautions
- Always check conditions in priority order (a > c > e)
- "generated" directories override condition a when present
- "models" directories are only checked if a and c are not met
- File extensions (like .py) are not considered in this logic
- The path must be parsed exactly as provided by the observation

Current observations and environment feedback always override this skill.