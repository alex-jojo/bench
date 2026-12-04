---
name: multi-select-ol02-r15
description: |
  Provisional Skill: Section Inclusion Rules for Onboarding Letters
---

### Provisional Skill: Section Inclusion Rules for Onboarding Letters

**Supported Rules:**
- **Section `a` (Position & Start Date)** is **always required**.  
  *Evidence:* Every successful episode in the training data includes section `a` with correct fields. In this case, the first write of `a` was rewarded (R15, step 1), but a duplicate later invalidated the draft.  
- **Section `c` (Training Details)** is **required when `cohort_training` is true**.  
  *Evidence:* In this case, `cohort_training` was true, and section `c` was correctly written (R15, step 3, reward 1).  
- **Section `f` (Access Slot)** is **required when `normally_remote` is true**.  
  *Evidence:* `normally_remote` was true here, and section `f` was correctly written (R15, step 4, reward 1).  

**Unresolved Alternatives:**
- **Section `b` (Contact Info)** may be **required when `cross_city_move` is true** (even if `support_requested` is false).  
  *Observation:* Section `b` was included here (R15, step 2, reward 1), but its inclusion is ambiguous. The policy allows sections to depend on up to two attributes, and `cross_city_move` is true here. However, no explicit rule confirms this dependency.  
- **Section `d` (Relocation Support)** may be **required when `cross_city_move` is true** (despite `support_requested` being false).  
  *Observation:* The work order included `relocation_contact` and `relocation_deadline`, but no section `d` was written. This omission may have contributed to the task failure (`task_success: false`).  

**Excluded Possibilities:**
- **Section `e` (Equipment Details)** is **not required when `company_equipment` is false**.  
  *Evidence:* `company_equipment` was false here, and no section `e` was written. The draft was not penalized for omitting it.  

**Key Takeaway:**  
The draft failed due to a **duplicate section `a`** (R15, step 5) and potential omissions (e.g., relocation sections). Future tasks must ensure **no duplicates** and verify all attribute-driven section requirements (e.g., `cross_city_move` → relocation sections).
