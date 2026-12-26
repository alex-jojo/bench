# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on a prioritized set of conditions, ensuring consistent and predictable outcomes across the codebase.

## Possible Strategies
Evaluate file paths against a strict hierarchical order of conditions: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co06-h01**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` map directly to `@example/payments` regardless of deeper directories.
- **hierarchical-path-evaluation**: Establishes strict evaluation order (a > b > c/d/e) and defines fallback behavior.
- **CO-co06-h02**: Paths with `v2` and `generated` directories may map to `@example/sdk-tooling` if condition a is false and the file ends with `.py`.

## Execution Checklist
1. **Parse the file path** into components: `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`
2. **Check condition a**: Is the directory immediately after `sdk/tests/` exactly `payments`?  
   - `orders` ≠ `payments` → Condition a is **false**
3. **Check condition b**: Does the path start with `sdk/tests/`?  
   - `sdk/tests/orders/...` → Condition b is **true**
4. **Assign team**: Based on condition b, the team is **@example/core**
5. **Verify**: No further conditions (c/d/e) need evaluation since condition b was true.

## Cautions
- Must follow strict evaluation order: a → b → c/d/e → default
- Default team assignment (`@example/core`) requires explicit confirmation
- File extension (`.test.ts` in this case) may affect condition f evaluation (`.py` files), but does not override earlier conditions
- `v2` directories at any depth are only evaluated if conditions a and b are false

Current observations and environment feedback always override this skill.