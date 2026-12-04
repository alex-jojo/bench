---
name: multi-select-ol11-r15
description: |
  Provisional Skill
---

### Provisional Skill

**Sections a and b are always required in the onboarding letter. Section f is included when `cohort_training` is true.**

#### Observations from Trajectory R15:
- **Sections a, b, and f** were included in the successful draft.  
- **Section a** (position and start date) and **section b** (contact details) were written regardless of the flags, suggesting they are **always required**.  
- **Section f** (access slot) was included because `cohort_training` was **true** in this case. This aligns with the reference data containing a `training_date` and `access_slot` field, which may be tied to cohort training logistics.  

#### Evidence for Inclusion:
- **Sections a and b**: No flags influenced their inclusion; they were written in all steps and succeeded.  
- **Section f**: Only included when `cohort_training` was **true** (observed in this trajectory).  

#### Unresolved Alternatives:
- The policy allows sections to depend on **at most two attributes**. While `cohort_training` explains section f here, other attributes (e.g., `normally_remote`, `support_requested`) were not tested for this section.  
- **Section f** may also depend on `training_date` being present in the reference, but the policy emphasizes attribute-based rules, not reference data presence.  

#### Excluded Possibilities:
- **Sections unrelated to the flags** (e.g., relocation support) were not included, even though `support_requested` was **true**. This suggests `support_requested` does not trigger additional sections in this policy.  

#### Limitations:
- A single example cannot confirm that `cohort_training` **always** requires section f. Further testing is needed to rule out other conditions (e.g., `company_equipment` or `cross_city_move`).  
- Alternative explanations (e.g., `access_slot` being a universal field) remain plausible but untested.
