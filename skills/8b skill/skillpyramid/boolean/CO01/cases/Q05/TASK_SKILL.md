# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to team ownership using structured conditions and CODEOWNERS policy.

## Possible Strategies
1. Check if path matches payments module pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check if path starts with sdk/tests/
3. If not, check for presence of generated/v2/models directories
4. Default to core team if none match

## Retrieved Lessons
- Use payments directory check (a) as primary condition
- Override special directory checks (c/d/e) when payments module is present
- Maintain strict condition evaluation order

## Execution Checklist
- Split path into components
- Check if path starts with sdk/tests/payments/ (condition a)
  - If true, return @example/payments
- Check if path starts with sdk/tests/ (condition b)
  - If true, return @example/quality
- Check for presence of generated/v2/models directories (conditions c/d/e)
  - If true, return @example/sdk-tooling
- If none match, return @example/core

## Cautions
- Conditions must be evaluated in strict order
- Payments module takes precedence over special directories
- Default rule only applies when all conditions fail
- Test files in payments module always belong to payments team

Current observations and environment feedback always override this skill.