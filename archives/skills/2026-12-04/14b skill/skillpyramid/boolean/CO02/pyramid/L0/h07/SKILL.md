---
name: CO-co02-h07
description: |
  Provisional Skill for Path-to-Team Assignment
---

### Provisional Skill for Path-to-Team Assignment

**Observation:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **@example/payments**, regardless of deeper directories like `generated`, `models`, or `v1`.  

**Evidence from Trajectory H07:**  
- Path: `sdk/src/payments/v1/generated/models/refund.ts`  
- Condition **a** is satisfied (immediate directory after `sdk/src/` is `payments`).  
- The presence of `generated` and `models` (conditions **c** and **e**) does **not** override condition **a**.  
- The incorrect label `@example/sdk-tooling` was submitted, but the correct label is `@example/payments`.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` directories would override condition **a** in other cases.  
- The order of conditions (e.g., whether **a** is checked before **c**/**e**) is critical but unspecified in the task structure.  

**Future Guidance:**  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Only consider **c**, **d**, or **e** if **a** is false.
