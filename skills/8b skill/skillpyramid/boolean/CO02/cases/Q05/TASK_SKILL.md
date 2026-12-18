# Determine Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path using prioritized path interpretation rules.

## Possible Strategies
1. Split the file path into components
2. Check conditions in order:
   - Condition a: Directory immediately after sdk/src/ or sdk/tests/ is payments
   - Condition b: Path starts with sdk/tests/
   - Condition (c/d/e): Any directory component is generated, v2, or models
3. Use default (core team) if all conditions fail

## Retrieved Lessons
- Prioritize condition a over b, and b over c/d/e
- Test files in sdk/tests/ directory belong to quality team
- Generated/v2/models directories at any depth trigger sdk-tooling team

## Execution Checklist
- Split path into components using `/` as delimiter
- Check if directory immediately after sdk/src/ or sdk/tests/ is payments (condition a)
- If not, check if path starts with sdk/tests/ (condition b)
- If not, check for generated/v2/models directories at any depth (condition c/d/e)
- If none match, default to core team

## Cautions
- Conditions must be evaluated in strict order
- Generated/v2/models directories can appear at any depth
- Test files in sdk/tests/ directory trigger quality team ownership
- Always verify the filename extension (e.g., .ts, .py) as part of path analysis

Current observations and environment feedback always override this skill.