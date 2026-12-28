# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using repository-specific rules.

## Possible Strategies
Analyze the file path against priority conditions (a, b, c/d/e) in order. If none match, apply the default. Special attention is given to filename endings and directory components as per retrieved examples.

## Retrieved Lessons
- CO-co12-h10: Filename ending with `.py` may override condition b (path starts with `sdk/tests/`).
- CO-co12-h11: `generated` directory components override `sdk/tests/` unless `payments` is explicitly present.
- CO-co12-h12: `sdk/tests/` paths map to `@example/quality` unless overridden by other conditions.

## Execution Checklist
1. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes → Team is `@example/quality` unless overridden by other conditions.
2. **Check condition f**: Does the filename end with `.py`?  
   - Yes → Team is `@example/sdk-tooling` (overrides condition b).
3. **Check condition c**: Does the path contain a `generated` directory?  
   - Yes → Team is `@example/sdk-tooling` (overrides condition b).
4. **Check condition d**: Does the path contain a `v2` directory?  
   - Yes → Team is `@example/sdk-tooling` if not overridden.
5. **Check condition e**: Does the path contain a `models` directory?  
   - Yes → Team is `@example/sdk-tooling` if not overridden.
6. **Default**: If none of the above conditions are met, team is `@example/core`.

## Cautions
- Condition f (filename ends with `.py`) may override condition b in practice.
- `generated` directory components override `sdk/tests/` unless `payments` is explicitly present.
- Always verify against all conditions in order, as retrieved examples show conflicting priorities.
Current observations and environment feedback always override this skill.