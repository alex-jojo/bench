

**Skill:**  
If the file path starts with `sdk/src/payments` or `sdk/tests/payments`, the team is `@example/payments`. If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` in any directory, the team is `@example/sdk-tooling`. If the path starts with `sdk/tests/` but does not include `generated`, `v2`, or `models`, the team is `@example/quality`. Otherwise, the default is `@example/core`.

**Unresolved Alternatives:**  
- Paths starting with `sdk/src/payments` but containing `generated`, `v2`, or `models` (e.g., H07) may conflict with the rule, as `@example/payments` was submitted but marked incorrect. This suggests the presence of `generated`, `v2`, or `models` might override the `payments` rule, but this contradicts other cases (e.g., H05). Further clarification is needed to resolve this ambiguity.  
- The role of file extensions (e.g., `.py`, `.ts`) in determining the team remains unclear, as they do not consistently align with the observed labels.  

**Supporting Trajectory IDs:**  
- H01, H05, H09, H10, H13, H15, H20 (confirm `@example/payments` for `payments`-prefixed paths).  
- H03, H06, H17, H19 (confirm `@example/sdk-tooling` for `sdk/tests/` paths with `generated`, `v2`, or `models`).  
- H08, H12, H18 (suggest `@example/sdk-tooling` or `@example/core` for ambiguous cases).