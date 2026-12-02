# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on the repository's CODEOWNERS policy, applying the conditions in order of priority.

## Possible Strategies
Evaluate the file path against the conditions in order (a, b, c, d, e, f), using the first matching condition. If none apply, use the default. The conditions are checked in this sequence: 
1. **a**: Directory after `sdk/src/` or `sdk/tests/` is exactly `payments`.
2. **b**: Path starts with `sdk/tests/`.
3. **c**: Directory contains `generated`.
4. **d**: Directory contains `v2`.
5. **e**: Directory contains `models`.
6. **f**: Filename ends with `.py`.

## Retrieved Lessons
- **CO-co08-h09**: Condition **a** takes precedence over **e** when both are true. 
- **CO-co08-h06**: Condition **e** (models) overrides **a** in cases where `models` is present.
- **CO-co08-h08**: Condition **c** (generated) takes precedence over **a** and **b** when applicable.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - For `sdk/src/payments/v1/custom/codecs/refund_codec.py`, the directory after `sdk/src/` is `payments` → **a is true**.
2. **If a is true**: Assign team `@example/payments`.  
   - No conflicting conditions (e, c, d, f) are met here. 
3. **If a is false**: Check condition b (path starts with `sdk/tests/`).  
   - This path does not start with `sdk/tests/` → **b is false**.
4. **If b is false**: Check condition c (contains `generated`).  
   - No `generated` directory → **c is false**.
5. **If c is false**: Check condition d (contains `v2`).  
   - The path has `v1` → **d is false**.
6. **If d is false**: Check condition e (contains `models`).  
   - No `models` directory → **e is false**.
7. **If e is false**: Check condition f (filename ends with `.py`).  
   - Filename ends with `.py` → **f is true**, but **a** was already true and takes precedence.

## Cautions
- Conditions may have exceptions or overlapping matches. Always verify against the full path structure and precedence rules.
- The presence of `v1` or `custom` directories does not override condition **a** in this context.
- If a path satisfies both **a** and **e**, **e** takes precedence (as seen in CO-co08-h06), but this case does not apply here.
- The filename extension (`.py`) is only relevant if no higher-priority conditions are met.

Current observations and environment feedback always override this skill.