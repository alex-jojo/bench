

```markdown
## Skill: Determine Team Based on File Path Conditions

### Evaluation Order and Rules
1. **Check for `v2` directory**: If the path contains a directory named `v2` at any depth, assign to `@example/sdk-tooling`. This overrides all other conditions.
2. **Check for `sdk/src/payments/` or `sdk/tests/payments/`**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. This is only valid if no `v2` directory is present.
3. **Check for `sdk/tests/`**: If the path starts with `sdk/tests/`, assign to `@example/quality`. This overrides `payments` if the path includes `payments` in the directory structure.
4. **Check for `generated` directory**: If the path contains a directory named `generated`, assign to `@example/sdk-tooling`.
5. **Check for `models` directory or `.py` filename**: If the path contains a directory named `models` or ends with `.py`, assign to `@example/core`.

### Unresolved Alternatives
- **Conflict between `v2` and `payments`**: The presence of `v2` in the path always overrides `payments` regardless of the directory structure.
- **`models` and `generated` interactions**: If both `models` and `generated` are present, `generated` takes precedence over `models` in the context of `sdk/src/payments/`.
- **`models` in `sdk/tests/`**: If the path includes `models` in `sdk/tests/`, the team is `@example/quality` unless overridden by `v2` or `generated`.

### Instance-Specific Guidance
- **Prioritize `v2`**: Always check for `v2` first, as it overrides all other conditions.
- **`sdk/src/payments/` vs. `sdk/tests/payments/`**: If the path starts with `sdk/tests/payments/`, the team is `@example/payments` unless the path also starts with `sdk/tests/`, in which case `@example/quality` takes precedence.
- **`.py` files**: If the filename ends with `.py` and no overriding conditions are met, assign to `@example/core`.
```