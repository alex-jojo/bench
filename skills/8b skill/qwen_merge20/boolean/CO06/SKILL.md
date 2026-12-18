

```markdown
## Merged Skill

**Decision Procedure:**

1. **Check for Condition `a` (payments directory):**  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), the team is **@example/payments**. This overrides all other conditions.  
   *Example:* `sdk/tests/payments/v2/generated/models/refund.test.ts` → `@example/payments`.

2. **Check for Condition `b` (tests directory):**  
   If the path starts with `sdk/tests/` but does **not** satisfy condition `a`, the team is **@example/quality**.  
   *Example:* `sdk/tests/orders/v1/test_dispatch.py` → `@example/quality`.

3. **Check for Condition `c/d/e` (generated, v2, models):**  
   If any directory component is `generated`, `v2`, or `models`, the team is **@example/core**. This overrides condition `b` but not condition `a`.  
   *Example:* `sdk/src/orders/v2/generated/models/dispatch.py` → `@example/core`.

4. **Check for Condition `f` (filename ends with `.py`):**  
   If none of the above apply and the filename ends with `.py`, the team is **@example/sdk-tooling**.  
   *Example:* `sdk/src/models/refund.py` → `@example/sdk-tooling`.

5. **Default:**  
   If none of the above apply, the team is **@example/core**.  

---

**Unresolved Conflicts and Guidance:**

- **Condition `a` Mapping:**  
  While most sources (H01, H06, H13, H16) map condition `a` to `@example/payments`, H19 suggests it might map to `@example/core`. This discrepancy remains unresolved and requires further validation. Prioritize `@example/payments` unless explicit feedback contradicts it.

- **Condition `c/d/e` Mapping:**  
  Some sources (H02, H03) map `generated` to `@example/sdk-tooling`, while others (H18, H20) map it to `@example/core`. This conflict is unresolved. The skill prioritizes `@example/core` for `generated`, `v2`, or `models` directories unless overridden by condition `a`.

- **Condition `b` Mapping:**  
  H04 and H17 map `sdk/tests/` to `@example/quality`, while H07 and H08 suggest `@example/core`. This is unresolved, but the skill defaults to `@example/quality` for condition `b` unless condition `a` applies.

- **Condition `f` (`.py` files):**  
  The `.py` filename (condition `f`) is treated as a secondary condition, mapping to `@example/sdk-tooling` only if no prior conditions apply. This aligns with H05 and H18 but may require refinement.

**Instance-Specific Guidance:**  
- **Prioritize `a` over all other conditions.**  
- **Use `c/d/e` as a secondary check for `@example/core`.**  
- **Treat `sdk/tests/` paths as `@example/quality` unless `a` applies.**  
- **Default to `@example/core` if no conditions match.**  
```