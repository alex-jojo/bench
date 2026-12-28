# Determine Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership for file paths under sdk/tests/payments/ using standardized path analysis.

## Possible Strategies
1. Check if the path starts with sdk/tests/ (condition b)
2. Check for directory components (c: generated, d: v2, e: models)
3. Check if filename ends with .py (condition f)
4. Default to core if none apply

## Retrieved Lessons
- path-based-team-assignment (prioritizes sdk/tests/)
- CO-co05-h17 (focuses on tests/payments)
- CO-co05-h06 (handles generated files)

## Execution Checklist
1. Check if path starts with "sdk/tests/":
   - True → team: @example/quality
   - False → proceed to next check

2. Check for directory components:
   - If "generated" exists → team: @example/sdk-tooling
   - If "v2" exists → team: @example/core
   - If "models" exists → team: @example/core
   - If none → proceed to next check

3. Check if filename ends with ".py":
   - True → team: @example/core
   - False → proceed to next check

4. Default:
   - team: @example/core

## Cautions
- Conditions must be evaluated in strict order: a → b → c → d → e → default
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

Current observations and environment feedback always override this skill.