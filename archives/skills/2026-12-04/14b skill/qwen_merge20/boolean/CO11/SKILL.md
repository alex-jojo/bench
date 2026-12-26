

### **Final Skill: Path-to-Team Mapping Decision Procedure**

**Order of Conditions (Evaluated in Sequence):**  
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.  
   - *Priority*: Highest. Overrides all other conditions.  
   - *Example*: `sdk/src/payments/v2/models/refund_codec.py` → `@example/payments`.  

2. **Condition b + (c/d/e) + f**: If the path starts with `sdk/tests/` (condition **b**) and contains `generated` (c), `v2` (d), or `models` (e) at any depth **and** the filename ends with `.py` (condition **f**), assign to `@example/sdk-tooling`.  
   - *Example*: `sdk/tests/payments/v2/custom/models/test_refund_codec.py` → `@example/sdk-tooling`.  

3. **Condition c**: If the path contains `generated` (at any depth), assign to `@example/core`.  
   - *Example*: `sdk/src/payments/v2/generated/codecs/refund_codec.ts` → `@example/core`.  

4. **Condition e**: If the path contains `models` (at any depth), assign to `@example/sdk-tooling`.  
   - *Example*: `sdk/tests/orders/v2/models/dispatch.test.ts` → `@example/sdk-tooling`.  

5. **Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign to `@example/quality`.  
   - *Example*: `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` → `@example/quality`.  

6. **Default**: Assign to `@example/core` for all other cases.  

---

### **Instance-Specific Guidance**  
- **Precedence**: Condition **a** (payments) takes absolute priority over all others.  
- **Generated/Models/V2**: These directories override **a** **only** when combined with **b** and **f** (e.g., `sdk/tests/.../v2/models/... .py`).  
- **Test Files**: Paths under `sdk/tests/` default to `@example/quality` unless explicitly matched by **b + (c/d/e) + f** or **e**.  
- **Unresolved Conflicts**:  
  - Trajectory **H12** (`sdk/tests/payments/v2/generated/models/refund.test.ts`) was labeled `@example/core` despite **a** being true. This suggests **c** (generated) may override **a** in some cases, but this is not consistently supported by other sources.  
  - Trajectory **H19** indicates `@example/core` should not be the default for non-`payments` paths, but no clear alternative exists.  

---

### **Examples**  
| Path | Team | Reason |  
|------|------|--------|  
| `sdk/src/payments/v2/generated/models/refund_codec.ts` | `@example/payments` | Condition **a** applies. |  
| `sdk/tests/payments/v2/models/test_refund_codec.py` | `@example/sdk-tooling` | **b + e + f** applies. |  
| `sdk/src/orders/v2/generated/models/dispatch.py` | `@example/core` | **c** applies. |  
| `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` | `@example/quality` | **b** applies (no **c/d/e** or **f**). |  
| `sdk/src/core/utils.py` | `@example/core` | Default case. |  

---

### **Unresolved Alternatives**  
- **Generated/Models/V2** under `sdk/tests/payments/` may map to `@example/core` (as in H12) or `@example/payments` (as in H08).  
- The role of **f** (`.py` files) in overriding **a** or **b** is unclear without additional data.  
- The correct fallback for non-`payments`/non-test paths (e.g., `sdk/src/core/...`) remains ambiguous.