# File Ownership Classification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path patterns in order of precedence to map to team ownership rules derived from historical observations.

## Possible Strategies
1. Check if path starts with `sdk/tests/payments/` (condition a) → map to `@example/payments`
2. Check if path starts with `sdk/tests/` (condition b) → map to `@example/quality`
3. Check if path contains `v2` directory (condition d) → map to `@example/payments`
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` (condition a) always map to `@example/payments`, overriding other conditions like `generated` (c) or `v1` (d).
- Paths starting with `sdk/tests/` (condition b) map to `@example/quality`, even if they contain `generated` (c) or `v1` (d) directories.
- `v2` directories (condition d) map to `@example/payments` but only when other conditions fail.
- `generated` (c) and `models` (e) directories have no explicit mapping in observations.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/tests/payments/`?  
  - If yes → Label: `@example/payments` (skip remaining checks)
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → Label: `@example/quality` (skip remaining checks)
- **Check condition d**: Does the path contain a directory named `v2`?  
  - If yes → Label: `@example/payments` (skip remaining checks)
- **Default**: If none of the above → Label: `@example/core`

## Cautions
- Condition a (payments) takes precedence over condition b (quality) when both apply.
- `v2` directories (condition d) map to payments but only when other conditions fail.
- `generated` (c) and `models` (e) directories have no explicit mapping in observations.
- The filename ending with `.py` (condition f) is not a standalone condition but may influence default behavior.

Current observations and environment feedback always override this skill.