# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, team is `@example/core`.
2. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, team is `@example/payments`.
3. Check for `generated` directories (condition c), `v2` directories (condition d), or `models` directories (condition e). If any are found, team is determined based on priority.
4. Check if the filename ends with `.py` (condition f). If true, team is `@example/core`.
5. Default to `@example/core` if none of the above conditions are met.

## Retrieved Lessons
- **CO-co09-h13**: Files in `sdk/src/payments/` directory are assigned to `@example/payments`.
- **CO-co09-h18**: Test files in `sdk/tests/payments/` are assigned to `@example/payments`.
- **CO-co09-h20**: Paths with `generated/models/` are assigned to `@example/quality`.

## Execution Checklist
1. **Check path start**: Does the path start with `sdk/tests/`?  
   - If yes: Team = `@example/core`.
2. **Check directory structure**:  
   - Is the directory immediately after `sdk/src/` exactly `payments`?  
     - If yes: Team = `@example/payments`.
3. **Check for higher-priority directories**:  
   - Does the path contain `generated/`, `v2/`, or `models/`?  
     - `generated/` → `@example/quality`  
     - `v2/` → `@example/core`  
     - `models/` → `@example/sdk-tooling`
4. **Check filename**: Does the filename end with `.py`?  
   - If yes: Team = `@example/core`.
5. **Default**: If none of the above, Team = `@example/core`.

## Cautions
- Conditions must be evaluated in strict priority order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all except `sdk/tests/`.
- Ensure the path analysis strictly follows the directory structure rules.
- The filename ending with `.py` is only a fallback if no higher-priority conditions are met.

Current observations and environment feedback always override this skill.