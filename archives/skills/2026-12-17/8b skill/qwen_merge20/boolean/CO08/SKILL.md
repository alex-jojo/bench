

```markdown
## Team Ownership Decision Skill

### Priority Conditions & Team Mapping
1. **Condition e (models directory)**: If the path contains a directory named `models` at any depth, assign to `@example/sdk-tooling`.  
   - *Example*: `sdk/src/payments/v1/custom/models/refund.py` → `@example/sdk-tooling` (H02, H05, H08, H16).  
   - *Unresolved*: Conflicts with `@example/quality` in some contexts (H06).  

2. **Condition c (generated directory)**: If the path contains a directory named `generated`, assign to `@example/sdk-tooling`.  
   - *Example*: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `@example/sdk-tooling` (H05, H08).  

3. **Condition d (v2 directory)**: If the path contains a directory named `v2`, assign to `@example/core` **unless** the path starts with `sdk/tests/payments/` (see below).  
   - *Example*: `sdk/tests/payments/v2/generated/models/test_refund.py` → `@example/core` (H07).  
   - *Conflict*: Some examples map `v2` to `@example/payments` (H14, H19).  

4. **Condition a (payments directory)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   - *Example*: `sdk/tests/payments/v1/custom/models/test_refund.py` → `@example/payments` (H10, H13, H19).  
   - *Override*: `v2` or `models` directories do **not** override this rule (H19).  

5. **Condition b (tests root)**: If the path starts with `sdk/tests/`, assign to `@example/quality` **unless** `a` or `e` is met.  
   - *Example*: `sdk/tests/orders/v1/custom/models/test_dispatch.py` → `@example/quality` (H15).  
   - *Conflict*: `models` directory overrides this (H16).  

6. **Default**: If none of the above apply, assign to `@example/core`.  

---

### Instance-Specific Guidance
- **Prioritize `models` (e)** over `tests` (b) for `@example/sdk-tooling`.  
- **`v2` (d)** maps to `@example/core` unless nested under `sdk/tests/payments/` (then `@example/payments`).  
- **`payments` (a)** takes precedence over `v2` or `models` in its directory hierarchy.  
- **Unresolved Conflicts**:  
  - `v2` may map to `@example/payments` in some contexts (H14) or `@example/core` (H07).  
  - `models` may map to `@example/sdk-tooling` or `@example/quality` depending on the path (H06 vs. H16).  
- **Edge Cases**: Verify if `v2` or `models` in nested directories override `a` or `b` (e.g., `sdk/tests/payments/v2/models/`).  

### Example Application
- **Path**: `sdk/src/payments/v2/generated/models/refund_codec.ts`  
  - **Condition a** (payments) → `@example/payments` (overrides `v2`/`generated`).  
- **Path**: `sdk/tests/payments/v2/generated/models/test_refund.py`  
  - **Condition a** (payments) → `@example/payments` (overrides `v2`/`generated`).  
- **Path**: `sdk/src/orders/v2/custom/models/dispatch.ts`  
  - **Condition e** (models) → `@example/sdk-tooling` (overrides `v2`).  
```