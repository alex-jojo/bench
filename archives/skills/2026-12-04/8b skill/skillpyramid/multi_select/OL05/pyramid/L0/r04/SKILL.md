---
name: multi-select-ol05-r04
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules**  
1. **Section a (Position & Start Date)**: Always required.  
   - *Evidence*: Included in all successful attempts (trajectory R04).  
   - *Unresolved*: No conflicting evidence; always included regardless of flags.  

2. **Section b (Contact Info)**: Always required.  
   - *Evidence*: Included in all successful attempts (trajectory R04).  
   - *Unresolved*: No conflicting evidence; always included regardless of flags.  

3. **Section c (Training Details)**: Required if `cohort_training` is true.  
   - *Evidence*: Included in R04 (flag: `cohort_training` = true).  
   - *Untested*: No evidence for `cohort_training` = false.  

4. **Section d (Handover Details)**: Required if `company_equipment` is true.  
   - *Evidence*: Included in R04 (flag: `company_equipment` = true).  
   - *Untested*: No evidence for `company_equipment` = false.  

5. **Section f (Access Slot)**: Required if `normally_remote` is true.  
   - *Evidence*: Included in R04 (flag: `normally_remote` = true).  
   - *Untested*: No evidence for `normally_remote` = false.  

**Excluded Possibility**  
- **Section e (Relocation Support)**: Not required if `cross_city_move` is false.  
  - *Evidence*: Excluded in R04 (flag: `cross_city_move` = false) despite `support_requested` = true.  
  - *Unresolved*: Could be triggered by `support_requested` = true, but no evidence confirms this rule.  

**Key Distinction**  
- The trajectory rules out section e being required for `support_requested` = true (since it was excluded when `cross_city_move` = false).  
- Section e’s inclusion remains unresolved, as it could depend on other attributes (e.g., `support_requested`).  

**Unresolved Alternative**  
- Section e might require `support_requested` = true, but this is not confirmed by R04.  

**Applicability**  
These rules apply to the given instance (R04) and are consistent with the observed success. Future cases may require testing additional conditions (e.g., `support_requested` for section e).
