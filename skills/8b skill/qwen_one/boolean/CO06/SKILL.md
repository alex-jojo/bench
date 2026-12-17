

The correct team ownership for the given file paths can be determined by the following prioritized rules:

1. **Payments Team**: If the path is under `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the team is `@example/payments`. This applies even if the filename is `.py` or `.ts`, as seen in H05 and H16.

2. **Core Team**: If the path starts with `sdk/tests/`, the team is `@example/core`. This applies to all test files, regardless of their directory structure or filename extension (e.g., H07, H08, H19).

3. **SDK-Tooling Team**: If the path contains any of the directories `generated`, `v2`, or `models` (at any depth), the team is `@example/sdk-tooling`. This includes files like those in H05, H18, and H19.

4. **Quality Team**: If none of the above conditions are met and the filename ends with `.py`, the team is `@example/quality`. This applies to files like H14 and H20.

**Unresolved Alternatives**: 
- The mapping between `generated`, `v2`, or `models` and `sdk-tooling` may occasionally conflict with other rules (e.g., H18, which has both `generated` and `models` but is correctly assigned to `core`). This suggests that `generated` and `models` might have higher priority in certain contexts, but the rules are not fully consistent. 

**Instance-Specific Guidance**: 
- Prioritize `payments` directories over other conditions. 
- Use `sdk/tests/` as a clear indicator for `core`. 
- Treat `generated`, `v2`, and `models` as secondary indicators for `sdk-tooling`, but override them if other conditions apply. 
- Default to `quality` for `.py` files not meeting other criteria. 

This skill leverages the observed patterns in correct submissions to classify teams based on directory structure and filename extensions.