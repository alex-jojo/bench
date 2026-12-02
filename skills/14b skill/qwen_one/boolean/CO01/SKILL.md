

### Skill for Future Cases

**Rule:**  
If the file path starts with `sdk/tests/` (condition **b**) and the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**), assign `@example/payments`.  
Otherwise, if the file path starts with `sdk/tests/` (condition **b**) and contains `generated` (condition **c**) or `models` (condition **e**) at any depth, assign `@example/quality`.  
Otherwise, if the file path is in `sdk/src/` (not tests) and contains `generated` (condition **c**) or `models` (condition **e**) at any depth, assign `@example/core`.  
Default to `@example/core`.

**Supporting Trajectories:**  
- **H07, H12:** `sdk/tests/payments/...` with `custom/codecs` → `@example/payments` (condition **a** and **b**).  
- **H06, H08, H09:** `sdk/tests/...` with `generated` or `models` → `@example/quality` (condition **b** and **c**/**e**).  
- **H02, H10, H15, H16:** `sdk/src/...` with `generated` or `models` → `@example/core` (condition **c**/**e** and not **b**).  

**Unresolved Alternatives:**  
- Files in `sdk/src/` with `custom/` (e.g., **H11**) may require additional rules if `@example/sdk-tooling` is needed.  
- Files in `sdk/tests/` with `custom/` and `codecs` (e.g., **H06**) are correctly assigned to `@example/quality` despite `custom`, but `custom` alone does not override the rule.  

**Instance-Specific Guidance:**  
- Prioritize **a** and **b** for `@example/payments`.  
- Use **c** and **e** in `sdk/tests/` for `@example/quality`.  
- Use **c** and **e** in `sdk/src/` for `@example/core`.  
- Default to `@example/core` if no conditions apply.