

**Skill:**  
If the path contains the directory `v2` (fact d) or `models` (fact e) at any depth, the team is `@example/core`. If the path starts with `sdk/tests/` (fact b), the team is `@example/quality`. If the path starts with `sdk/src/payments/` (fact a), the team is `@example/payments`. If the path contains `generated` (fact c), the team is `@example/sdk-tooling`. If none of these conditions are met, the default is `@example/core`.  

**Condition Order:**  
1. Check for `v2` or `models` (d/e) → `@example/core`  
2. Check for `sdk/tests/` (b) → `@example/quality`  
3. Check for `sdk/src/payments/` (a) → `@example/payments`  
4. Check for `generated` (c) → `@example/sdk-tooling`  
5. Default → `@example/core`  

**Guidance:**  
- Prioritize `v2`/`models` (d/e) over `sdk/tests/` (b) and `sdk/src/payments/` (a) for `@example/core`.  
- `generated` (c) overrides all other conditions except when explicitly overridden by higher-priority rules (e.g., `sdk/tests/` in H14).  
- `sdk/src/payments/` (a) maps to `@example/payments` unless `v2`/`models` (d/e) are present, which take precedence.  
- Resolve conflicts by evaluating conditions in the specified order, ensuring `v2`/`models` (d/e) and `generated` (c) are checked first.  

**Unresolved Alternatives:**  
- Could `generated` (c) in nested directories (e.g., `v2/generated`) still apply? The rules specify `generated` at any depth, so this is already covered.  
- Could `v2`/`models` (d/e) in non-payment paths (e.g., `orders/v2/models`) map to `@example/core`? Confirmed in H01 and H19, but requires validation for other modules.  
- Could `sdk/src/payments/` (a) map to `@example/core` in some cases (e.g., H17)? Confirmed, but inconsistent with H02, suggesting context-dependent mappings.  

**Instance-Specific Notes:**  
- The presence of `v2`/`models` (d/e) in paths under `sdk/src/payments/` (a) overrides the `payments` team, mapping to `@example/core`.  
- `generated` (c) takes precedence over `sdk/tests/` (b) in H14, but this may not apply universally.  
- Ensure `v2`/`models` (d/e) are checked before `sdk/tests/` (b) and `sdk/src/payments` (a) to align with H01 and H17.