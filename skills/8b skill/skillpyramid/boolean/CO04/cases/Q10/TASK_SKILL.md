# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a changed file by evaluating its path against prioritized conditions.

## Possible Strategies
1. **Check for payments directory (a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for sdk/tests prefix (b)**: If the path starts with `sdk/tests/` and no other overriding conditions apply, assign to `@example/sdk-tooling`.
3. **Check for generated/v2/models directories (c/d/e)**: If any of these directories exist at any depth in the path, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/quality`.

## Retrieved Lessons
- **v2 directories** (condition d) consistently map to `@example/sdk-tooling` (CO-co04-h18).
- **sdk/tests paths** (condition b) default to `@example/sdk-tooling` unless overridden by `generated`, `v2`, or `models` directories (CO-co04-h19).
- **payments directories** (condition a) take precedence over other conditions (CO-co04-h15).
- **generated directories** (condition c) also map to `@example/sdk-tooling` (CO-co04-h04).

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - For `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`: No (`orders` ≠ `payments`).
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - For `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`: No.
- **Check condition d**: Does the path contain `v2` at any depth?  
  - For `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts`: Yes (`v2` is a directory component).
- **Assign team**: Based on condition d, assign to `@example/sdk-tooling`.

## Cautions
- **Condition priority**: Always evaluate conditions in order (a → b → c/d/e). Overriding conditions (e.g., `v2`) take precedence.
- **Path parsing**: Ensure directory components are correctly identified at all depths. For example, `generated/models` satisfies both c and e.
- **File type**: The `.ts` extension does not affect team ownership in this case.

Current observations and environment feedback always override this skill.