---
name: multi-select-ol03-r02
description: |
  Skill Output
---

### Skill Output  
**Supported Rules:**  
- **`c` (Training schedule)** is required when `cohort_training` is true (employee attends cohort training).  
- **`e` (Relocation support)** is required when `support_requested` is true (employee requested relocation support).  
- **`f` (Remote access)** is required when `normally_remote` is true (employee usually works remotely).  

**Applicability:**  
- `c` is included because `cohort_training` is true.  
- `e` is included because `support_requested` is true.  
- `f` is included despite the reward being 0, as the policy may require it for remote work.  

**Unresolved Alternatives:**  
- **`x` (Referral award)** and **`y` (Anniversary benefit)** are untested possibilities. The evidence does not mention referrals or anniversaries, so their inclusion is unverified.  
- **`d` (Equipment handover)** is not required because `company_equipment` is false, but it was not added.  

**Evidence Summary:**  
- **`a` (Appointment)` and `b` (Onboarding contact)** are included based on the need for a welcome letter and onboarding process.  
- **`e` (Relocation support)** is explicitly required by the employee’s request.  
- **`f` (Remote access)** is included despite ambiguous policy, as the employee works remotely.  

**Unconfirmed Inclusion:**  
- `x` and `y` are not required by the facts, but their inclusion in the draft suggests they were untested.  

**Conclusion:**  
The correct sections should include `a`, `b`, `c`, `e`, and `f`. `x` and `y` are untested and should be excluded.
