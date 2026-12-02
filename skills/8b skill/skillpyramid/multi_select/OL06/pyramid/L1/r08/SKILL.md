---
name: multi-select-ol06-r08
description: |
  Onboarding Letter Section Inclusion Rules with Reuse of Core Employee Details
---

### Onboarding Letter Section Inclusion Rules with Reuse

**Supported Rules:**  
1. **Section "a" (Position & Start Date) and "b" (Contact Information):** Always included via reuse of core employee details.  
   - *Evidence:* Present in all successful attempts (trajectory R08).  
   - *Rule:* Required regardless of attributes.  
   - *Reuse:* [reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]  

2. **Section "e" (Relocation Support):** Included if `support_requested` is true.  
   - *Evidence:* Trajectory R08 includes "e" because `support_requested` is true.  
   - *Rule:* Required when `support_requested = true`.  

3. **Section "f" (Access Slot):** Included if `normally_remote` is true.  
   - *Evidence:* Trajectory R08 includes "f" because `normally_remote` is true.  
   - *Rule:* Required when `normally_remote = true`.  

**Untested Possibilities:**  
- **Section "d" (Training):** Not included in R08, but `cohort_training` is false.  
  - *Evidence Rules Out:* If `cohort_training = false`, section "d" is excluded.  
- **Section "c" (Equipment):** Not included in R08, but `company_equipment` is false.  
  - *Evidence Rules Out:* If `company_equipment = false`, section "c" is excluded.  

**Unresolved Alternatives:**  
- **Section "g" (Handover Details):** Not included in R08.  
  - *Possibility:* May depend on `cross_city_move` or `support_requested`, but no evidence confirms this.  
  - *Rule:* Not yet validated.  

**Applicability:**  
- Rules apply to the recorded conditions in trajectory R08.  
- A single example cannot establish an "always" or "never" rule for untested cases (e.g., section "g").  

**Citation:**  
- Trajectory R08: `support_requested = true`, `normally_remote = true`, and `cohort_training = false`/`company_equipment = false` directly influence section inclusion.
