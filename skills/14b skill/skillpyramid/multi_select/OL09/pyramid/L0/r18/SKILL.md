---
name: multi-select-ol09-r18
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules**  
- **Section "a" (Appointment)** is required when the employee starts a new role, as evidenced by the successful inclusion in trajectory R18.  
- **Sections "x" (Referral award)** and **"y" (Anniversary benefit)** are required regardless of specific employee conditions, as they were included in the successful submission for R18.  

**Applicability**  
- The inclusion of "a" aligns with the universal need for an appointment in onboarding.  
- "x" and "y" appear to be mandatory under the company's fixed policy, even when unrelated to the employee's relocation or remote status.  

**Unresolved Alternatives**  
- **Section "e" (Relocation support)** was not added in R18 despite the employee requesting relocation support. This may indicate that "e" is conditionally required (e.g., only if `cross_city_move` is true), but this remains untested here.  
- **Section "c" (Training schedule)** was not added, though `cohort_training` is true. This suggests the policy may not require "c" for cohort training, but this is unconfirmed.  
- **Section "f" (Remote access)** was not added, even though `normally_remote` is true. This may imply it is not required for remote employees, but further testing is needed.  

**Evidence**  
- Trajectory R18 successfully used sections **a, x, y** under conditions:  
  - `support_requested = true`  
  - `normally_remote = true`  
  - `cohort_training = true`  
  - `cross_city_move = false`  
  - `company_equipment = false`  

**Conclusion**  
Stick to **a, x, y** for this instance. Avoid untested sections like **c, d, e, f** unless additional evidence mandates them.
