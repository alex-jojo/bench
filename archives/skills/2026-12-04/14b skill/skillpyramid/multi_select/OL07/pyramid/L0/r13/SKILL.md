---
name: multi-select-ol07-r13
description: |
  Provisional Skill: Section Inclusion Based on Support Requested
---

### Provisional Skill: Section Inclusion Based on Support Requested

**Observations from Trajectory R13:**
- The employee requested relocation support (`support_requested: true`).
- The draft included sections **a**, **b**, **c**, and **e**, but the task failed (`task_success: false`).
- The reference data includes `relocation_contact` and `relocation_deadline` (used in section **e**), but no other sections were added.

**Established Rules:**
- **Section e** is included when `support_requested: true` (as evidenced by its inclusion here).
- However, the failure suggests **another required section was missing**. The reference data also includes `handover_method` and `handover_date`, which may map to a section **d** (not written in this attempt).

**Unresolved Alternatives:**
- The policy allows sections to depend on up to two attributes. While `support_requested: true` necessitates section **e**, other attributes (e.g., `cross_city_move: false`, `normally_remote: true`) may trigger additional sections not tested here.
- Section **d** (handover details) might be required regardless of flags, or only when `company_equipment: true` (which is false here). This remains unconfirmed.

**Conclusion:**
- **Include section e** when `support_requested: true`.
- **Test whether section d** (handover details) is required independently or under other conditions (e.g., `company_equipment: true`). This case does not rule out its necessity.
