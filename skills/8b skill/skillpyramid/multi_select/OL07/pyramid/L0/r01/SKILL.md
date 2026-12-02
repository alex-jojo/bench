---
name: multi-select-ol07-r01
description: |
  **Skill: Onboarding Letter Section Inclusion Rules**
---

**Skill: Onboarding Letter Section Inclusion Rules**  
**Supported Rules:**  
1. **Always Required:**  
   - Section **a** (Position, Start Date) is always included.  
   - Section **b** (Contact Name, Email) is always included.  

2. **Conditional Inclusion:**  
   - Section **c** (Training Session, Date) is included if `cohort_training` is true.  
   - Section **d** (Handover Method, Date) is included if `company_equipment` is true.  
   - Section **f** (Access Slot) is included if `normally_remote` is true.  

**Excluded Sections:**  
- Section **e** (Relocation Contact, Deadline) is excluded because `cross_city_move` is false and `support_requested` is false.  
- Section **g** (Referral Code) and **h** (Benefit Name) are not tied to any flags in this case, but their inclusion is unresolved.  

**Unresolved Alternatives:**  
- The benefit name (`benefit_name`) may depend on untested conditions (e.g., remote work policies or company-specific rules).  
- Section **e** could be required if `support_requested` were true, but this case rules out its necessity.  

**Evidence:**  
- Trajectory **R01** includes sections **a**, **b**, **c**, **d**, and **f** with correct values, aligning with the flags.  
- Sections **e**, **g**, and **h** are omitted, consistent with the absence of triggering conditions.  

**Limitation:**  
A single example (R01) does not establish universal rules. For instance, `normally_remote` might not always require section **f**, and `support_requested` could trigger other sections in different contexts.
