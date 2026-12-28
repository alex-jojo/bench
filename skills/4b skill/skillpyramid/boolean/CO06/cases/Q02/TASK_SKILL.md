# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path using path-based conditions and delegate to a reusable logic skill.

## Possible Strategies
Evaluate the file path against a series of conditions in order. If a condition is met, assign the corresponding team. If none are met, use the default team.

## Retrieved Lessons
- CO-co06-h13: Assigns teams to file paths using a rule-based approach with delegated path analysis.
- CO-co06-h15: Assigns teams to file paths based on directory and filename patterns using a reusable evaluation skill.
- CO-co06-h01: Uses the team-assignment-by-path skill to determine team ownership based on file path conditions.

## Execution Checklist
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign team `@example/quality`.
2. If condition b is false, check if any of the following directories exist at any depth: `generated` (condition c), `v2` (condition d), or `models` (condition e). If true, assign team `@example/core`.
3. If none of the above conditions are met, check if the filename ends with `.py` (condition f). If true, assign team `@example/core`.
4. If all conditions are false, assign the default team `@example/core`.

## Cautions
- Conditions are evaluated in the specified order.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.
- Current observations and environment feedback always override this skill.