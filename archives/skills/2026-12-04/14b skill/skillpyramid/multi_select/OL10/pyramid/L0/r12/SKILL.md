---
name: multi-select-ol10-r12
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Inclusion Rules (from trajectory R12):**
1. **Section `e` (relocation details)** is included when `cross_city_move` is **true** (observed in this case, with `relocation_contact` and `relocation_deadline` fields populated).
2. **Section `c` (training details)** is included when `cohort_training` is **true** (observed here, with `training_session` and `training_date` fields populated).
3. **Section `d` (relocation support)** is excluded when `support_requested` is **false** (no attempt to write section `d` in this case).
4. **Section `f` (equipment details)** is excluded when `company_equipment` is **false** (no attempt to write section `f` here).

**Unresolved Alternatives:**
- The policy allows sections to depend on **up to two attributes**. For example, sections like `a` (position/start date) or `b` (contact info) might always be required regardless of flags, but this cannot be confirmed from a single example.
- The exclusion of sections like `d` (support) or `f` (equipment) is confirmed here, but **other scenarios** (e.g., `support_requested=true` or `company_equipment=true`) remain untested and could override these rules.

**Evidence:**
- Trajectory R12 successfully included sections `a`, `b`, `c`, and `e` based on the observed flags (`cross_city_move=true`, `cohort_training=true`, `support_requested=false`, `company_equipment=false`).
- No reward was given for the `submit` call, but `task_success=true` confirms the draft met requirements.
