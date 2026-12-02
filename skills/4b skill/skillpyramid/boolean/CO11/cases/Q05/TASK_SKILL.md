# determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team ownership for a file path based on directory structure and conditions.

## Possible Strategies
Evaluate the path against conditions in order: check if the path starts with `sdk/src/payments/` (a), then `sdk/tests/` (b), then look for `generated` (c), `v2` (d), or `models` (e) directories. If none apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co11-h17**: Prioritizes `v2` directory components when `payments` is not present.
- **CO-co11-h06**: Assigns `@example/core` if `v2` is present and `payments` is not the immediate child.
- **CO-co11-h15**: Uses `payments-module-identifier` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/`?  
   - Path: `sdk/src/orders/v2/custom/models/dispatch.ts` → **No** (directory is `orders`).

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/src/...` → **No**.

3. **Check condition c**: Does the path contain a `generated` directory?  
   - Path: `sdk/src/orders/v2/custom/models/...` → **No**.

4. **Check condition d**: Does the path contain a `v2` directory?  
   - Path: `sdk/src/orders/v2/...` → **Yes**.

5. **Apply condition d**: Since `v2` is present and `payments` is not the immediate child directory, assign team `@example/core`.

## Cautions
- Conditions must be checked in strict order.  
- `v2` takes precedence over `models` and `generated` if `payments` is not present.  
- Default (`@example/core`) applies only when none of the conditions are met.  

Current observations and environment feedback always override this skill.