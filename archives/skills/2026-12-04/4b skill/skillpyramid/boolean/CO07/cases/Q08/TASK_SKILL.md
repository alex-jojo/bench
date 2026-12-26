# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the defined conditions in order. If none apply, use the default team based on the module.

## Retrieved Lessons
- **CO-co07-h07**: When none of a, b, c are true, check for `v2` (condition d) and filename ending with `.py` (condition f).
- **CO-co07-h13**: The presence of `v2` (condition d) maps to `@example/sdk-tooling` when no other conditions are met.
- **CO-co07-h17**: Paths with `payments` directory after `sdk/tests/` map to `@example/payments`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - Path: `sdk/src/orders/...` → **False**.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/src/...` → **False**.

3. **Check condition c**: Is there a directory component `generated`?  
   - Path: `sdk/src/orders/...` → **False**.

4. **Check condition d**: Is there a directory component `v2`?  
   - Path: `sdk/src/orders/v2/...` → **True**.

5. **Check condition f**: Does the filename end with `.py`?  
   - Filename: `dispatch_codec.ts` → **False**.

6. **Default**: If none of the above conditions are met, determine the team based on the module. The directory after `sdk/src/` is `orders`, which maps to `@example/sdk-tooling` due to the presence of `v2`.

## Cautions
- Ensure the path is analyzed strictly according to the rules, and defaults are applied only when conditions are not met.
- The presence of `v2` (condition d) overrides other conditions when no higher-priority conditions are met.
- The default team for `v2` is `@example/sdk-tooling`, but this may vary based on context.