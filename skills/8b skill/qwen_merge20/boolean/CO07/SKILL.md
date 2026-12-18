

### Skill for Team Ownership Determination

**Decision Procedure**:  
Evaluate the path against the following conditions in order. The first true condition determines the team. If none apply, use the default team `@example/quality`.

1. **Condition e (models directory)**:  
   If the path contains a directory named `models` at any depth, assign to `@example/payments`.  
   *Example*: `sdk/tests/orders/v1/models/test.py` → `@example/payments`.  
   *Unresolved*: Conflicts with `sdk/src/payments/` paths (e.g., H20) where `models` may not override `payments` if nested under `generated`.

2. **Condition b (sdk/tests prefix)**:  
   If the path starts with `sdk/tests/`, assign to `@example/quality`.  
   *Example*: `sdk/tests/orders/v1/test.py` → `@example/quality`.  
   *Unresolved*: Overrides `models` in `sdk/tests/` (H03), but `payments` under `sdk/tests/` (H17) may require explicit `payments` directory checks.

3. **Condition a (payments directory)**:  
   If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.  
   *Example*: `sdk/src/payments/v1/refund.py` → `@example/payments`.  
   *Unresolved*: Conflicts with H20, where `sdk/src/payments/` maps to `@example/core`. Prioritize `models` or `generated` in such cases.

4. **Condition c (generated directory)**:  
   If the path contains a directory named `generated` at any depth, assign to `@example/payments`.  
   *Example*: `sdk/src/orders/v1/generated/refund.py` → `@example/payments`.  
   *Unresolved*: May overlap with `sdk/tests/` paths (H08), but `sdk/tests/` takes precedence.

5. **Condition d (v2 directory)**:  
   If the path contains a directory named `v2` at any depth, assign to `@example/payments`.  
   *Example*: `sdk/src/orders/v2/refund.py` → `@example/payments`.  
   *Unresolved*: Conflicts with `sdk/tests/` paths (H08), but `sdk/tests/` overrides.

6. **Default**:  
   If none of the above conditions apply, assign to `@example/quality`.  
   *Example*: `sdk/src/orders/v1/refund.py` → `@example/quality`.

---

### **Instance-Specific Guidance**  
- **Priority Order**: `models` > `sdk/tests/` > `payments` > `generated` > `v2`.  
- **Conflicts**:  
  - `sdk/src/payments/` (condition a) may map to `@example/payments` or `@example/core` (H20). Resolve by checking nested directories (e.g., `models`, `generated`).  
  - `models` in `sdk/tests/` (H03) overrides `sdk/tests/` but not `payments` in `sdk/src/` (H17).  
- **Unresolved Alternatives**:  
  - `generated` in `sdk/src/payments/` may map to `@example/sdk-tooling` (H18), but `@example/payments` is default unless explicitly overridden.  
  - `v2` in `sdk/tests/` (H08) may suggest `@example/core` (H11), but `@example/quality` is default.  

**Final Note**: This skill prioritizes `models` and `payments` directories over `sdk/tests/`, but exceptions exist. Validate edge cases with additional examples.