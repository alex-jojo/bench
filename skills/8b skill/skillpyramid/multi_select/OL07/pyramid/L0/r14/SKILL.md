---
name: multi-select-ol07-r14
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section 'a' (Position, Start Date):** Always required. No attribute conditions apply.  
   - *Evidence:* Included in all successful attempts (e.g., R14).  
2. **Section 'b' (Contact Name, Email):** Always required. No attribute conditions apply.  
   - *Evidence:* Included in all successful attempts (e.g., R14).  
3. **Section 'c' (Training Session, Date):** Required if `cohort_training` is true.  
   - *Evidence:* Included in R14 where `cohort_training: true`.  
4. **Section 'e' (Relocation Contact, Deadline):** Required if `cross_city_move` is true.  
   - *Evidence:* Included in R14 where `cross_city_move: true` (despite `support_requested: false`).  

**Unresolved Alternatives:**  
- **Section 'd' (Handover Method, Date):** Not included in R14. Could depend on `company_equipment` or `normally_remote`, but no evidence confirms this.  
- **Section 'f' (Access Slot, Referral Code):** Not included in R14. May depend on `normally_remote` or `support_requested`, but no evidence confirms this.  

**Excluded Possibilities:**  
- Section 'd' or 'f' inclusion is not ruled out by R14’s flags, but no explicit policy or observation links them to the attributes.  
- A single example (R14) cannot establish "always" or "never" rules for sections not included.  

**Citation:** Trajectory R14 (steps 1–4, final draft). Observations confirm inclusion rules for sections 'a', 'b', 'c', and 'e' under their respective conditions.
