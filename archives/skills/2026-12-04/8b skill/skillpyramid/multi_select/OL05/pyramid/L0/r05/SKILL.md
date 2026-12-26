---
name: multi-select-ol05-r05
description: |
  Provisional Skill: Section Inclusion Based on Attributes
---

### Provisional Skill: Section Inclusion Based on Attributes  
**Supported Rules:**  
1. **Section "a" (Position & Start Date)** is always required.  
2. **Section "b" (Contact Information)** is always required.  
3. **Section "c" (Training Details)** is required if `cohort_training` is true.  
4. **Section "d" (Relocation Support)** is required if `support_requested` is true.  
5. **Section "e" (Remote Access)** is required if `normally_remote` is true.  

**Applicability in This Case:**  
- Sections "a" and "b" were correctly included.  
- Section "c" was included because `cohort_training` is true.  
- Sections "d" and "e" were **missed** despite `support_requested` (true) and `normally_remote` (true). This explains the failed `task_success` (missing required sections).  

**Unresolved Alternatives:**  
- Could `company_equipment` (false) or `cross_city_move` (false) trigger other sections? The evidence does not confirm this, as no such sections were attempted.  
- Could the policy allow for fewer than two attributes to trigger a section? The policy states "at most two," but this case does not test that.  

**Cited Evidence:**  
- Trajectory ID R05: Final draft lacks sections "d" and "e" despite applicable attributes.  
- Rewards for sections "a," "b," and "c" confirm correct inclusion.  
- Submission occurred prematurely, missing required sections.  

**Conclusion:** The trajectory demonstrates that sections are required based on attribute values, but the failure highlights the need to include sections for `support_requested` and `normally_remote` when true.
