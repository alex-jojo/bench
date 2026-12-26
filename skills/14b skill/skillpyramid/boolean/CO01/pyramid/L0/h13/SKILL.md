---
name: CO-co01-h13
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation from Trajectory H13:**  
A file in `sdk/tests/...` with `generated` or `models` directories (conditions **b**, **c**, and **e**) was incorrectly labeled `@example/quality`. The correct team is likely **`@example/sdk-tooling`** when:  
- **b** (path starts with `sdk/tests/`) **AND**  
- (**c** or **e** is present at any depth).  

**Unresolved Alternatives:**  
- If the file were in `sdk/src/payments/...` (condition **a**), it would map to `@example/payments`.  
- If **b** alone (without **c** or **e**) were true, the label might be `@example/quality` or `@example/core` (default).  

**Instance-Specific Guidance:**  
- Prioritize **b** (test path) **AND** (**c** or **e**) → `@example/sdk-tooling`.  
- Avoid assuming **b** alone maps to `@example/quality` (as shown by H13's incorrect submission).  
- Default to `@example/core` only if none of **a**, **b**, or (**c**/**e**) apply.  

**Cited Trajectory:** H13.
