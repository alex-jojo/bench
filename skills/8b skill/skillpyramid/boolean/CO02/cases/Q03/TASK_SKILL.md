# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a)
3. If not, check if the path starts with `sdk/tests/` (Condition b)
4. If neither, check for directories named `generated`, `v2`, or `models` at any depth (Conditions c/d/e)
5. If none match, use the default rule (filename suffix)

## Retrieved Lessons
- team-ownership-rules: Applies prioritized conditions to determine ownership based on path components
- Conditions are evaluated in strict priority order: a > b > c/d/e
- Generated/v2/models directories can appear at any depth in the path
- File extensions (e.g., `.py`) are not considered in this logic

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "generated", "codecs", "refund_codec.py"]
- Check condition a: Path starts with `sdk/src/payments/` → True
- Apply @example/payments team (Condition a takes priority)
- Skip conditions b/c/d/e since a is satisfied

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- Default rule (filename suffix) only applies when all conditions fail
- Nested directories must be evaluated for all conditions

Current observations and environment feedback always override this skill.