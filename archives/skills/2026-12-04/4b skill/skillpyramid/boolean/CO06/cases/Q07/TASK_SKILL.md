# Codeowner Determination Based on Path Structure

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename suffix using prioritized rules.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for directory components `generated` (c), `v2` (d), or `models` (e).
4. If none of the above, check if the filename ends with `.py` (f).
5. Default to `@example/core` if no conditions are met.

## Retrieved Lessons
- **CO-co06-h01**: Paths under `sdk/src/payments/` map to `@example/payments`.
- **CO-co06-h20**: Paths containing `models` directory map to `@example/core`.
- **CO-co06-h06**: Prioritize directory structure over filename suffix.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Assign to `@example/payments`.
  - No → Proceed to condition b.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Assign to `@example/quality`.
  - No → Proceed to condition c.
- **Check condition c**: Does the path contain a `generated` directory?  
  - Yes → Assign to `@example/sdk-tooling`.
  - No → Proceed to condition d.
- **Check condition d**: Does the path contain a `v2` directory?  
  - Yes → Assign to `@example/core`.
  - No → Proceed to condition e.
- **Check condition e**: Does the path contain a `models` directory?  
  - Yes → Assign to `@example/core`.
  - No → Proceed to condition f.
- **Check condition f**: Does the filename end with `.py`?  
  - Yes → Assign to `@example/core`.
  - No → Default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- `payments` directories under `sdk/src/` or `sdk/tests/` override other conditions.
- `.py` files only override if no other conditions apply.
- Current observations and environment feedback always override this skill.