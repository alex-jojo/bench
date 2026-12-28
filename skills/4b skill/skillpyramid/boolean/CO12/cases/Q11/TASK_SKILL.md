# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the defined conditions in order. The first matching condition determines the team. If no condition is met, use the default.

## Retrieved Lessons
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/quality` when no other conditions are met.
- **Condition d** (directory component is `v2`) may map to `@example/sdk-tooling` if conditions a, b, or c/e are not met.
- **Condition f** (filename ends with `.py`) overrides condition b in some cases, but this path ends with `.ts`.

## Execution Checklist
1. **Check condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
   - Path: `sdk/tests/orders/...` → **False** (directory is `orders`).

2. **Check condition b**: The path starts with `sdk/tests/`.  
   - Path: `sdk/tests/orders/...` → **True** → Team: `@example/quality`.

3. **Check condition d**: A directory component is exactly `v2`.  
   - Path: `v2/` present → **True**, but condition b already applies, so this is not used.

4. **Check condition e**: A directory component is exactly `models`.  
   - Path: `models/` present → **True**, but condition b already applies.

5. **Default**: Use `@example/core` if none of the conditions are met.  
   - Not applicable here.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c/d/e).
- Filename endings (e.g., `.py`) may override path-based rules in specific cases, but this path ends with `.ts`.
- Ambiguities in condition prioritization may require further clarification.