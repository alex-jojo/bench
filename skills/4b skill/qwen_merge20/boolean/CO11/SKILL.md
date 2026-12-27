

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains `generated`, `v2`, or `models` in any directory, the team is `@example/sdk-tooling`. Otherwise, the default team is `@example/core`.  

**Unresolved Alternative:**  
The presence of `v2` in the path may override condition **a** in some cases, but the problem states that conditions are evaluated in order. This suggests that `payments` directories under `sdk/src/` or `sdk/tests/` always take precedence unless explicitly overridden by deeper conditions like `generated`, `v2`, or `models`.  

**Instance-Specific Guidance:**  
- Always prioritize **a** (payments under `sdk/src/` or `sdk/tests/`) first.  
- If `payments` is not directly under `sdk/src/` or `sdk/tests/`, check for `generated`, `v2`, or `models` in any directory.  
- If none of the conditions apply, default to `@example/core`.