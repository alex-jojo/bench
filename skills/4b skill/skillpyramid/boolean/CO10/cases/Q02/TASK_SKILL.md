# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the specified conditions and defaults.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, and f in order. Condition a (payments directory after sdk/src/) takes precedence over other conditions. If none apply, use the default.

## Retrieved Lessons
- **CO-co10-h12**: Condition a takes precedence over other directories like generated, v2, or models.
- **CO-co10-h13**: Generated and models directories can override condition a if present, but only when condition a is not met.
- **CO-co10-h14**: Default applies when conditions fail, but this is only relevant if condition a is not satisfied.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` exactly `payments`?  
   - For path `sdk/src/payments/v1/generated/codecs/refund_codec.py`, yes.  
   - **Team**: `@example/payments` (condition a applies first).

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - No, path starts with `sdk/src/`.  

3. **Check condition c**: Is there a directory component `generated`?  
   - Yes, but condition a already applies.  

4. **Check condition d**: Is there a directory component `v2`?  
   - No.  

5. **Check condition e**: Is there a directory component `models`?  
   - No.  

6. **Check condition f**: Does the filename end with `.py`?  
   - Yes, but condition a already applies.  

**Final Decision**: `@example/payments` (condition a is the first true condition).

## Cautions
- Conditions are evaluated in strict order. Always prioritize condition a if applicable.  
- Conflicting examples (e.g., CO-co10-h13) may require re-evaluation of condition precedence.  
- The default team (`@example/core`) is only used if none of the conditions apply.  
Current observations and environment feedback always override this skill.