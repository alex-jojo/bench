# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using a prioritized set of conditions.

## Possible Strategies
Evaluate the file path against conditions in order: a (payments directory), then b (tests), then c (generated), d (v2), e (models), and finally default. Conditions a, c, d, e are directory-based, while f (filename ending in .py) is file-based.

## Retrieved Lessons
- **CO-co10-h12**: Condition a (payments directory) takes precedence over other conditions.
- **CO-co10-h20**: If the path starts with `sdk/src/payments/`, the team is `@example/payments` regardless of subsequent directories.
- **CO-co10-h13**: Presence of `generated` and `models` may override a in some cases, but this is context-dependent (e.g., filename endings like `.py`).
- **CO-co10-h06**: `v2` directories influence team selection, but only if higher-priority conditions (like a) are not met.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/`?  
   - Yes → Team is `@example/payments`.  
   - No → Proceed to check condition b (path starts with `sdk/tests/`), then c, d, e, and finally default.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes → Team is `@example/quality`.  
   - No → Proceed to check condition c (directory contains `generated`), d (`v2`), e (`models`), and default.

3. **Check condition c**: Does the path contain a `generated` directory at any depth?  
   - Yes → Team is `@example/core` (unless overridden by higher-priority conditions).  
   - No → Proceed to check condition d (`v2`).

4. **Check condition d**: Does the path contain a `v2` directory at any depth?  
   - Yes → Team is `@example/sdk-tooling`.  
   - No → Proceed to check condition e (`models`).

5. **Check condition e**: Does the path contain a `models` directory at any depth?  
   - Yes → Team is `@example/core`.  
   - No → Default to `@example/core`.

6. **Default**: If none of the above conditions are met, team is `@example/core`.

## Cautions
- **Condition precedence**: Always evaluate conditions in order (a → b → c → d → e → default).  
- **Filename endings**: `.py` (condition f) is secondary to directory structures.  
- **Generated/models conflict**: These may override a only if a is not met (e.g., if path starts with `sdk/tests/` or contains `generated` in a way that conflicts with a).  
- **Example dependency**: The example in CO-co10-h13 (with `.py` filename) may not apply to `.ts` files, so a remains valid here.  

Current observations and environment feedback always override this skill.