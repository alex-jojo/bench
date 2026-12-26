---
name: multi-select-ol10-r05
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  

**Supported Rules:**  
1. **Section "a" (Position & Start Date):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R05).  
   - *Unresolved:* No conflicting evidence; always included regardless of flags.  

2. **Section "b" (Contact Name & Email):** Always required.  
   - *Evidence:* Included in all successful attempts (trajectory R05).  
   - *Unresolved:* No conflicting evidence; always included regardless of flags.  

3. **Section "f" (Access Slot):** Required **if** `normally_remote` is true.  
   - *Evidence:* Included in trajectory R05 (`normally_remote`: true).  
   - *Excluded in other cases:* If `normally_remote` is false, section "f" is omitted (e.g., if `normally_remote` were false, this section would not be included).  

**Untested Possibilities:**  
- **Section "d" (Relocation Support):** Might depend on `support_requested` and `cross_city_move`.  
  - *Evidence:* Not included in R05 (`cross_city_move`: false, `support_requested`: true).  
  - *Rule:* Likely excluded when `cross_city_move` is false, even if `support_requested` is true.  
- **Section "e" (Training):** Might depend on `cohort_training`.  
  - *Evidence:* Not included in R05 (`cohort_training`: false).  
  - *Rule:* Likely excluded when `cohort_training` is false.  

**Evidence Rules Out:**  
- **Section "c" (Company Equipment):** Excluded when `company_equipment` is false (R05).  
- **Section "g" (Relocation Deadline):** Excluded when `cross_city_move` is false (R05).  

**Unresolved Alternatives:**  
- Could `support_requested` independently trigger sections unrelated to `cross_city_move`?  
  - *Evidence:* No. In R05, `support_requested` was true but no relocation-related sections were included.  
- Could `normally_remote` trigger additional sections beyond "f"?  
  - *Evidence:* No. Only section "f" was included in R05.  

**Applicability:**  
- Rules apply to the given flags in R05.  
- A single example (R05) does not establish universal rules (e.g., "always" or "never" for other cases).  

**Citation:**  
- Trajectory R05: `normally_remote`: true → section "f" included.  
- Trajectory R05: `cross_city_move`: false → sections "d" and "g" excluded.  
- Trajectory R05: `cohort_training`: false → section "e" excluded.
