---
name: multi-select-ol01-r20
description: |
  Provisional Skill: Onboarding Letter Section Inclusion and Field Accuracy
---

### Provisional Skill: Onboarding Letter Section Inclusion and Field Accuracy

**Observed Rules:**
1. **Section f (Access Slot)** must use the exact `access_slot` value from the work order. In trajectory R20, the incorrect date `2028-07-17` (vs. `2027-11-29`) caused a failed submission, even though other sections were correct. This shows that **a single incorrect field invalidates the entire letter**.
2. **Required sections depend on work order flags**:
   - `company_equipment: true` likely requires a section (unwritten in R20) about equipment issuance.
   - `support_requested: true` may require a relocation support section (unwritten in R20).
   - `cohort_training: true` necessitates section c (correctly included in R20).

**Unresolved Alternatives:**
- The policy does not clarify which sections are conditionally required (e.g., whether `normally_remote: true` excludes or includes certain sections).
- Trajectory R20 omitted sections that might be required by flags (e.g., equipment or relocation support), but this is not confirmed due to lack of feedback on missing sections.

**Evidence:**
- R20 failed due to section f's incorrect `access_slot` (observation: reward=0 for submit).
- Sections a, b, c, d were correctly filled (observation: reward=1 for each write).
- No feedback indicates missing sections, but the final draft lacked sections likely required by `company_equipment` and `support_requested` flags.

**Conclusion:**  
Always verify field values (especially `access_slot`) against the work order. Include sections based on flags, but the exact mapping between flags and sections remains unresolved.
