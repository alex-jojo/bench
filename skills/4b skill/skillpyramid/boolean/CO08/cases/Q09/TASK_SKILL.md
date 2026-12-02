# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, f in order. The first true condition determines the team. If none are true, use the default.

## Retrieved Lessons
- **Condition b (path starts with sdk/tests/)**: Maps to `@example/payments` when no higher-priority conditions are met.
- **Condition a (directory after sdk/tests/ is payments)**: Overrides condition b if the next directory is `payments`.
- **Condition e (directory component is models)**: Overrides conditions b, c, d, and e if `models` is present.
- **Condition c (directory component is generated)**: Overrides lower-priority conditions if `generated` is present.
- **Condition d (directory component is v2)**: Overrides lower-priority conditions if `v2` is present.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/tests/` exactly `payments`?  
   - For path `sdk/tests/orders/...`, the next directory is `orders`, so **no**.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes, the path starts with `sdk/tests/`.

3. **Check condition c**: Is there a directory component exactly `generated`?  
   - No, the path is `sdk/tests/orders/v2/custom/codecs/...`.

4. **Check condition d**: Is there a directory component exactly `v2`?  
   - Yes, `v2` is present in the path. However, condition b is already true and is evaluated first.

5. **Check condition e**: Is there a directory component exactly `models`?  
   - No, the path does not include `models`.

6. **Check condition f**: Does the filename end with `.py`?  
   - No, the filename is `.test.ts`.

**Team Assignment**: Since condition b is the first true condition, the team is `@example/payments`.

## Cautions
- Conditions must be evaluated in order. The default team is used only if all conditions are false.
- If a path contains `models` in any directory, condition e overrides all other conditions.
- The presence of `generated` or `v2` in deeper directories does not override condition b if it is already true.