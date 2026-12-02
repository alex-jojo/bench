

### **Instance-Specific Skill for Path-to-Team Mapping**

**Decision Procedure:**  
Evaluate the file path in the following order of conditions. The first true condition determines the team. If none apply, use the default.

1. **Condition a**:  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`), assign **`@example/payments`**.  
   - **Example**: `sdk/tests/payments/v2/generated/models/test_refund_codec.py` → `@example/payments`.  
   - **Rationale**: Condition **a** takes precedence over all other conditions (including `generated`, `v2`, `models`, or `sdk/tests/` alone).  

2. **Condition b**:  
   If the path starts with `sdk/tests/` **and** condition **a** is false, assign **`@example/quality`**.  
   - **Example**: `sdk/tests/orders/v1/generated/models/test_dispatch.py` → `@example/quality`.  
   - **Rationale**: Condition **b** applies to test paths outside `payments`, even if deeper directories like `generated` or `models` exist.  

3. **Condition c/d/e**:  
   If the path contains any of `generated`, `v2`, or `models` at any depth (regardless of location), assign **`@example/sdk-tooling`**.  
   - **Example**: `sdk/src/orders/v2/generated/models/dispatch_codec.py` → `@example/sdk-tooling`.  
   - **Rationale**: These directories indicate generated or versioned code, managed by the SDK tooling team.  

4. **Default**:  
   If none of the above conditions are met, assign **`@example/core`**.  
   - **Example**: `sdk/src/core/utilities/helper.py` → `@example/core`.  

---

### **Key Resolutions of Conflicts**  
- **`generated`/`v2`/`models` vs. `payments`**:  
  Condition **a** (payments) takes precedence over **c/d/e** (generated/v2/models). For example, `sdk/src/payments/v2/generated/models/refund_codec.py` → `@example/payments`, not `@example/sdk-tooling`.  

- **`sdk/tests/` vs. `generated`/`models`**:  
  If the path starts with `sdk/tests/` and **a** is false, **b** (quality) applies **before** **c/d/e** (tooling). For example, `sdk/tests/orders/v1/generated/models/test_dispatch.py` → `@example/quality`, not `@example/sdk-tooling`.  

- **`sdk/tests/` + `payments`**:  
  If the path starts with `sdk/tests/payments/`, **a** applies, overriding **b** and **c/d/e**.  

---

### **Unresolved Alternatives**  
- **`@example/core`**:  
  No explicit examples confirm what patterns map to `@example/core`. It is the fallback for paths that do not match **a**, **b**, or **c/d/e**.  

- **`.py` Files**:  
  Condition **f** (`.py` files) is not explicitly tied to any team in the merged rules. It does not influence the decision unless it is part of a deeper condition (e.g., `generated/models/.py` would still trigger **c/d/e**).  

- **`v2` Alone**:  
  A path like `sdk/src/core/v2/...` would trigger **c/d/e** (v2) and map to `@example/sdk-tooling`, even without `generated` or `models`.  

---

### **Instance-Specific Guidance**  
- **Prioritize condition a** for `payments`-related paths.  
- **Condition b** applies to test paths outside `payments`.  
- **Conditions c/d/e** (generated/v2/models) apply to non-test, non-payments paths.  
- **Default to `@example/core`** only when no other condition is met.  

This structure ensures clarity and resolves conflicts observed in historical submissions.