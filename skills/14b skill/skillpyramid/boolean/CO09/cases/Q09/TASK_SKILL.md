# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path based on CODEOWNERS policy using structured conditions

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and c/d/e) to determine team ownership, prioritizing immediate directory structure over nested components

## Retrieved Lessons
- CO-co09-h02: Custom file path analysis with focus on models and payments directories
- CO-co09-h11: Path interpretation emphasizing directory depth and component matching
- CO-co09-h04: Team assignment based on directory structure and file type

## Execution Checklist
1. Split the path into components and identify filename
2. Check if condition a is met (directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`)
   - If true, assign to `@example/payments`
3. If condition a is false, check if condition b is met (path starts with `sdk/tests/`)
   - If true, assign to `@example/quality`
4. If neither a nor b are met, check if any directory component matches `generated`, `v2`, or `models`
   - If true, assign to `@example/sdk-tooling`
5. If none of the above conditions are met, default to `@example/core`

## Cautions
- Ensure condition evaluation order is strictly followed
- Avoid misinterpreting nested directory structures as matching condition a
- Verify filename extension (.py) does not override directory-based assignments

Current observations and environment feedback always override this skill.