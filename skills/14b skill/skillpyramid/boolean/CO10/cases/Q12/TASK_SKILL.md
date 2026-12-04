# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path in the `sdk` directory based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (highest priority).
2. Check if the path contains `generated`, `v2`, or `models` directories (at any depth) and ends with `.py`.
3. If the path starts with `sdk/tests/` but does not meet the above conditions, assign to `@example/quality`.
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **path-to-team-assignment-rules**: Provides the foundation for evaluating path components against ownership criteria, emphasizing strict precedence of `payments` directory and composite conditions involving `generated`, `v2`, `models`, and `.py` files.

## Execution Checklist
1. **Split the path**: `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py` → components: `sdk`, `tests`, `orders`, `v2`, `custom`, `codecs`, `test_dispatch_codec.py`.
2. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?  
   - `sdk/tests/` → next directory is `orders` → ❌ No.
3. **Check composite condition (c/d/e + f)**:  
   - Any directory component `generated`, `v2`, or `models`? → `v2` is present ✅.  
   - Filename ends with `.py`? → `test_dispatch_codec.py` ✅.  
   - Composite condition met → Assign to `@example/sdk-tooling` ✅.
4. **Default**: Not needed as condition 2 was satisfied.

## Cautions
- `@example/payments` takes precedence over all other conditions.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- Ensure `sdk/tests/` paths are only assigned to `@example/quality` if no higher-priority conditions apply.

Current observations and environment feedback always override this skill.