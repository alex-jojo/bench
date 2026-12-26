# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, f in order. The first true condition determines the team. If none are true, use the default.

## Retrieved Lessons
- **CO-co08-h14**: The `models` directory (condition e) takes precedence over `v2` (condition d) when both are present.
- **CO-co08-h01**: `v2` (condition d) maps to `@example/core` unless overridden by other conditions.
- **CO-co08-h15**: Paths starting with `sdk/tests/` (condition b) map to `@example/quality`.

## Execution Checklist
1. **Check condition a**: Does the directory after `sdk/src/` equal `payments`?  
   - Path: `sdk/src/orders/v1/custom/models/dispatch.py` → No (directory is `orders`).

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/src/orders/v1/custom/models/dispatch.py` → No (starts with `sdk/src/`).

3. **Check condition c**: Does the path contain a directory component exactly `generated`?  
   - Path: `sdk/src/orders/v1/custom/models/dispatch.py` → No (`generated` not present).

4. **Check condition d**: Does the path contain a directory component exactly `v2`?  
   - Path: `sdk/src/orders/v1/custom/models/dispatch.py` → No (`v1` is present).

5. **Check condition e**: Does the path contain a directory component exactly `models`?  
   - Path: `sdk/src/orders/v1/custom/models/dispatch.py` → Yes (`models` is present).

6. **Default**: If no conditions are met, assign `@example/core`.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f). 
- `models` (e) overrides `v2` (d) when both are present, as seen in CO-co08-h14.
- Ensure the path is parsed correctly and conditions are checked in the specified order.
- The default team (`@example/core`) applies only when none of the conditions are met.