---
name: multi-select-ol03-r19
description: |
  Provisional Skill: Section Uniqueness and Required Inclusion
---

### Provisional Skill: Section Uniqueness and Required Inclusion

**Observed Rule:**  
Sections must be added exactly once per required section ID. Duplicate sections (e.g., section `a` in trajectory R19) invalidate the draft, even if fields are correct. The system rewards the first correct addition of a section but penalizes duplicates (observed in step 5 of R19, where the second `write_section("a")` earned 0 reward).

**Evidence for Inclusion:**  
- Sections `a`, `b`, `c`, and `e` were appended in R19, but the duplicate `a` caused task failure. This confirms that **duplicate sections are strictly prohibited**.  
- The work order flags (`support_requested: true`) likely require sections related to relocation support (e.g., `e` in R19), but unresolved alternatives exist for which sections map to which flags (e.g., `handover_method` and `referral_code` in the reference data are unaccounted for in the draft).

**Evidence for Exclusion:**  
- The absence of a section for `company_equipment` (flag: `false`) or `normally_remote` (flag: `false`) suggests these attributes may not trigger section inclusion. However, this is untested, as no episode explicitly tests their exclusion.

**Unresolved Alternatives:**  
- The mapping between flags (e.g., `cohort_training: true`) and sections (e.g., `training_session` in section `c`) is confirmed, but other combinations (e.g., `cross_city_move: false` and `support_requested: true`) may require further testing to determine if sections like `e` are always required or conditionally included.  
- The role of `handover_method` and `referral_code` in the reference data remains unexplored in this trajectory.  

**Actionable Rule:**  
Avoid adding duplicate sections. Verify that all required sections are included once, based on the work order flags and reference data. Unresolved cases (e.g., flag-to-section mappings for `company_equipment` or `normally_remote`) require further testing.  

**Cited Trajectory:**  
- R19: Duplicate section `a` caused task failure despite correct field values.
