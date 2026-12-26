---
name: CO-co05-h17
description: |
  Skill: Path Ownership Determination for SDK Modules
---

### Skill: Path Ownership Determination for SDK Modules

**Observations from Trajectory H17:**
- Path: `sdk/tests/payments/v1/generated/models/refund.test.ts`
- Condition **a** is satisfied: The directory immediately after `sdk/tests/` is `payments`.
- Conditions **c** (generated) and **e** (models) are also true but occur **after** the `payments` directory in the path hierarchy.
- The filename does **not** end in `.py` (condition **f** is false).

**Key Rule Application:**
- **Condition a** takes precedence over other conditions (including **b**, **c**, **d**, **e**) because it directly identifies the module (`payments`) from the directory structure.
- Even though **c** and **e** are true, they are **not** the first-matching condition in the evaluation order.

**Correct Label:**  
`@example/payments` (not `@example/core` as submitted).

**Unresolved Alternatives:**  
- No evidence yet confirms whether generated/models directories in `sdk/tests/payments/` should override module ownership.  
- Further examples are needed to validate if **c**/**e** can ever override **a** in nested paths.  

**Instance-Specific Guidance:**  
Always prioritize condition **a** (explicit `payments` directory after `sdk/src/` or `sdk/tests/`) to determine module ownership. Use **c**, **d**, or **e** only if **a** is not satisfied.
