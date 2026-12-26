# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against conditions a, b, c in order. If none are true, apply the default. The three conditions and the default map to four different options.

## Retrieved Lessons
- **CO-co07-h07**: When none of the conditions a, b, c are met, the default is `@example/quality`.
- **CO-co07-h18**: The presence of `generated` in the path maps to `@example/core`, but this is overridden by earlier conditions.
- **CO-co07-h02**: Paths starting with `sdk/tests/` map to `@example/quality`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - Path: `sdk/src/orders/...` → **False**.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/src/...` → **False**.

3. **Check condition c**: Is there a directory component exactly `generated`?  
   - Path: `sdk/src/orders/...` → **False**.

4. **Apply default**: If none of the conditions are true, use the default.  
   - Based on `CO-co07-h07`, the default is `@example/quality`.

## Cautions
- Ensure conditions are evaluated in order. Default is used only when all conditions are false.
- Conflicting examples (e.g., `sdk/tests/payments/...`) suggest the default may vary, but the problem's rules prioritize condition order.
- The filename ending in `.py` (condition f) is not a deciding factor here.