---
name: multi-select-ol12-r20
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Sections `a` and `b` are always required** regardless of employee attributes.  
   - *Evidence:* In trajectory R20, sections `a` (position/start date) and `b` (contact info) were included in the successful draft, aligning with the reference data. No flags influenced their inclusion/exclusion.

2. **Section `d` (handover details) is required when `company_equipment` is true.**  
   - *Evidence:* In R20, `company_equipment: true` triggered the inclusion of section `d` (handover method/date). No conflicting flags (e.g., `cross_city_move: true`) excluded it.

3. **Sections related to training (`c`) are excluded when `cohort_training` is false.**  
   - *Evidence:* Trajectory R20 had `cohort_training: false`, and no training-related section (e.g., `c`) was included. The absence of `training_session` in the draft supports this.

4. **Relocation support sections (e.g., `e`) are excluded when `support_requested` is false.**  
   - *Evidence:* In R20, `support_requested: false` despite `cross_city_move: true` meant no relocation support section was included. The draft omitted fields like `relocation_contact` or `relocation_deadline`.

**Unresolved Alternatives:**
- **Section `d` might also depend on `cross_city_move` or `normally_remote`** (not tested here). The trajectory does not confirm whether handover details are tied to relocation or equipment alone.
- **Other sections (e.g., `c`, `e`) may have conditional rules** involving multiple attributes (e.g., `support_requested` and `cross_city_move` together). This case only tests `support_requested: false`.

**Applicability:**  
For future tasks, prioritize sections `a` and `b` always. Include `d` if `company_equipment` is true. Exclude training/relocation sections unless their specific flags (e.g., `cohort_training: true`, `support_requested: true`) are met. Verify other sections against the reference sheet for untested conditions.
