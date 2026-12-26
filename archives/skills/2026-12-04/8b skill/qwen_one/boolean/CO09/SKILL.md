

The skill is to determine the team based on the path's structure, prioritizing specific directory patterns. 

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. If the path starts with `sdk/tests/` and contains `generated` and `models`, the team is `@example/quality`. If the path starts with `sdk/tests/` and contains `generated` (but not `models`), the team is `@example/sdk-tooling`. Otherwise, the default is `@example/core`.  

**Unresolved Alternatives:**  
- Paths in `sdk/src/` or `sdk/tests/` with non-`payments` directories (e.g., `orders`) may require additional checks for `generated` or `models` to determine the team.  
- Cases where `generated` and `models` coexist in non-test paths (e.g., `sdk/src/`) need explicit rules to avoid ambiguity.  

**Instance-Specific Guidance:**  
Prioritize checking for `payments` directories first. For test files (`sdk/tests/`), use `generated` and `models` to differentiate between `@example/quality` and `@example/sdk-tooling`. Default to `@example/core` for all other cases.