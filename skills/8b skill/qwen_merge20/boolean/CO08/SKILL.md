

**Skill for Team Ownership Determination**

**Decision Procedure:**
1. **Check Condition a (Payments Directory):**  
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), assign to `@example/payments`.  
   - **Priority:** This condition takes precedence over all others.  
   - **Example:** `sdk/src/payments/v1/custom/models/refund_codec.ts` → `@example/payments` (H09, H13, H17, H19).

2. **Check Conditions c, d, or e (Generated, v2, Models):**  
   - If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.  
   - **Priority:** This overrides condition b (tests) but not condition a.  
   - **Examples:**  
     - `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` → `@example/sdk-tooling` (H08).  
     - `sdk/src/payments/v1/generated/codecs/refund_codec.ts` → `@example/sdk-tooling` (H20).  
   - **Conflict Note:** H06 and H14 show `models` (e) can map to `@example/quality`, but these are exceptions. Default to `@example/sdk-tooling` unless explicitly overridden.

3. **Check Condition b (Tests Path):**  
   - If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign to `@example/quality`.  
   - **Priority:** Only applies if conditions a and c/d/e are false.  
   - **Example:** `sdk/tests/orders/v1/custom/models/test_dispatch.py` → `@example/quality` (H15).  
   - **Conflict Note:** H16 shows `models` (e) overrides `sdk/tests/` (b), but this is an exception. Default to `@example/quality` unless `models` is explicitly present.

4. **Check Condition f (Filename Ends with .py):**  
   - If the filename ends with `.py`, assign to `@example/core`.  
   - **Priority:** Only applies if all previous conditions are false.  
   - **Example:** `sdk/tests/payments/v2/generated/models/test_refund.py` → `@example/core` (H07).  

5. **Default:**  
   - If none of the above conditions are met, assign to `@example/core`.  

---

**Instance-Specific Guidance:**  
- **Prioritize Condition a** for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.  
- **Condition c/d/e** (generated, v2, models) override `@example/quality` for paths starting with `sdk/tests/` (H16).  
- **Condition d (v2)** may map to `@example/core` (H07) or `@example/payments` (H14), but no consistent rule exists.  
- **Condition e (models)** is ambiguous (maps to `@example/sdk-tooling` or `@example/quality`). Default to `@example/sdk-tooling` unless explicitly overridden.  
- **Condition f (filename .py)** is a fallback, but some examples (H06) show it may not apply.  

**Unresolved Alternatives:**  
- **Condition d (v2):** Conflicting mappings to `@example/core` (H07) and `@example/payments` (H14).  
- **Condition e (models):** Conflicting mappings to `@example/sdk-tooling` (H02, H08, H16) and `@example/quality` (H06).  
- **Condition b (tests):** May be overridden by `models` (e) in some cases (H16), but not others.  

**Final Mapping:**  
- **@example/payments** → Condition a.  
- **@example/sdk-tooling** → Conditions c/d/e.  
- **@example/quality** → Condition b (if not overridden by e).  
- **@example/core** → Conditions f (fallback).  

**Example Application:**  
- `sdk/tests/payments/v2/generated/models/test_refund.py` → Condition a (payments) → `@example/payments`.  
- `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` → Condition c/d/e → `@example/sdk-tooling`.  
- `sdk/tests/orders/v1/custom/models/test_dispatch.py` → Condition b (tests) → `@example/quality` (unless `models` is present, which overrides).