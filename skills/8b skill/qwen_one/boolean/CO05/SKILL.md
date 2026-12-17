

Based on the historical submissions and feedback, the skill is to prioritize the following conditions in order:

1. **Condition a (payments directory)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/sdk-tooling`. This aligns with correct examples like H05 and H07.
2. **Condition b (tests directory)**: If the path starts with `sdk/tests/`, assign to `@example/core` unless it contains `generated`, `v2`, or `models` (Condition c/d/e), in which case assign to `@example/sdk-tooling`. This matches H08 and H15 but conflicts with H19, suggesting unresolved ambiguity.
3. **Condition c/d/e (generated/v2/models)**: If any of these directories exist, assign to `@example/sdk-tooling`. This fits H12 and H18.
4. **Condition f (filename ends with .py)**: If true, assign to `@example/quality` (e.g., H16). 
5. **Default**: If none apply, assign to `@example/core`.

**Unresolved Alternatives**: 
- Conflicts arise when `sdk/tests/` paths with `custom` or `test` in filenames (e.g., H19) require further rules to differentiate between `@example/sdk-tooling` and `@example/core`. 
- The exact mapping of conditions to labels remains partially unclear due to overlapping cases. 

**Instance-Specific Guidance**: 
- Prioritize `@example/sdk-tooling` for paths under `payments` or containing `generated/v2/models`. 
- Use `@example/core` for `sdk/tests/` paths without these markers. 
- Apply `@example/quality` for `.py` files unless overridden by other conditions.