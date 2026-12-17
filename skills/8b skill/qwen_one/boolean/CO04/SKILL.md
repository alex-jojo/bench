

Based on the historical submissions and the path interpretation rules, the skill to determine team ownership is as follows:

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/` and contains the directory `generated`, the team is `@example/sdk-tooling`. If the path starts with `sdk/tests/` but does not meet the above conditions, the team is `@example/quality`. If the file ends with `.py` and does not meet the above conditions, the team is `@example/core`.

**Unresolved Alternatives:**  
- The exact conditions for `.py` files may vary based on deeper directory structures.  
- Files in `sdk/tests/` without `generated` might occasionally be mapped to `@example/core` if they don't fit other criteria.  

**Instance-Specific Guidance:**  
Prioritize checking for `payments` directories first. For `sdk/tests/` paths, check for `generated` directories to assign to `@example/sdk-tooling`. Otherwise, default to `@example/quality` for `sdk/tests/` files, and use `@example/core` for `.py` files not fitting other rules.