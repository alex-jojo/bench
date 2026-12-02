# CODEOWNERS-FILE-TEAM-CLASSIFICATION

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify a file path into the correct CODEOWNERS team based on directory structure and filename rules.

## Possible Strategies
Evaluate the file path against the prioritized conditions (a, b, c, d, e) in order. Condition a (payments directory after sdk/src or sdk/tests) takes precedence over other conditions. Default is @example/core if no conditions apply.

## Retrieved Lessons
- CO-co08-h13: The path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfies condition **a** (payments directory after sdk/tests/), mapping to `@example/payments`.
- CO-co08-h12: The path `sdk/tests/payments/v1/generated/models/refund.test.ts` satisfies condition **a**, assigning `@example/payments`.
- CO-co08-h06: The path `sdk/src/payments/v1/custom/models/refund.py` is classified by condition **e** (models directory) overriding **a**, but this scenario is different as the path starts with `sdk/tests/`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/tests/` exactly `payments`?  
   - For `sdk/tests/payments/v1/custom/models/refund.test.ts`, yes.  
   - Assign team: `@example/payments`.  
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes, but condition a already applies.  
3. **Check conditions c, d, e**: Are there directories like `generated`, `v2`, or `models`?  
   - `models` is present, but condition a takes precedence.  
4. **Check condition f**: Does the filename end with `.py`?  
   - No, filename ends with `.ts`, so irrelevant here.

## Cautions
- Conditions are evaluated in strict order. Verify directory structure precisely.  
- Filename extensions only apply if condition f is explicitly required.  
- If the path starts with `sdk/tests/` and includes `payments` as an immediate directory, condition a always takes precedence.  
- The presence of `models` or other directories does not override condition a in this context.  

Current observations and environment feedback always override this skill.