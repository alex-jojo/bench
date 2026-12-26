

# Path-to-Team Mapping Skill

**Ordered Conditions and Default:**  
1. **Condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → assign to `@example/payments`.  
2. **Condition b**: The path starts with `sdk/tests/` → assign to `@example/quality`.  
3. **Condition c/d/e**: Any directory component is `generated`, `v2`, or `models` (at any depth) → assign to `@example/sdk-tooling`.  
4. **Default**: Assign to `@example/core` if none of the above conditions apply.

---

## **Key Rule Prioritization**
- **Condition a** takes precedence over all others. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is unconditionally `@example/payments`.  
- **Condition b** (paths starting with `sdk/tests/`) maps to `@example/quality`, **unless** the path also satisfies condition a (e.g., `sdk/tests/payments/...`).  
- **Conditions c/d/e** (presence of `generated`, `v2`, or `models`) map to `@example/sdk-tooling` **only if** neither a nor b apply.  
- **Default** to `@example/core` for all other cases.

---

## **Unresolved Conflicts and Guidance**
- **Conflict**: Some sources (e.g., H01, H04) suggest that `models` (e) overrides condition a, but **feedback confirms** that condition a (payments directory) **always takes precedence** (H07, H20).  
- **Special Case**: Paths with `v2` (d) **without** `payments` (a) may map to `@example/payments` (H12), but this is not explicitly supported by the task structure and may be an outlier.  
- **File Extension**: `.py` files (f) are **not** prioritized independently unless paired with other conditions (e.g., `models` in H05, `payments` in H09).  

---

## **Examples**
- `sdk/src/payments/v2/models/refund.py` → **@example/payments** (condition a)  
- `sdk/tests/orders/v1/generated/models/test_dispatch.py` → **@example/quality** (condition b)  
- `sdk/src/orders/v2/generated/models/dispatch_codec.ts` → **@example/sdk-tooling** (condition c/d/e)  
- `sdk/src/utils/config.py` → **@example/core** (default)  

---

## **Future Testing Recommendations**
- Validate whether `v2` (d) alone can map to `@example/payments` without `payments` (a).  
- Confirm if `generated` (c) or `models` (e) in `sdk/tests/` (b) override to `@example/quality` instead of `@example/sdk-tooling`.  
- Ensure `.py` files (f) are not treated as a standalone condition but only in conjunction with others (e.g., `models` + `.py` → `@example/sdk-tooling` or `@example/payments`).