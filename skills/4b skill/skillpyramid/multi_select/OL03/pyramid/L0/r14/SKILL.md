---
name: multi-select-ol03-r14
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes that **relocation support (e)** and **onboarding contact (b)** are required based on the employee's request for relocation support and the need for onboarding. However, **training schedule (c)** and **remote access (f)** are untested possibilities, as the employee is not attending cohort training and does not usually work remotely. **Referral award (x)** is an untested possibility, as the evidence does not support its inclusion. The policy may require **equipment handover (d)** due to the company issuing equipment, but this was not added in the trajectory, leading to task failure.  

**Supported Rules:**  
- **Relocation support (e)** applies because `support_requested` is true.  
- **Onboarding contact (b)** is required for standard onboarding processes.  
- **Training schedule (c)** is excluded due to `cohort_training` being false.  
- **Remote access (f)** is untested, as `normally_remote` is false.  
- **Referral award (x)** is untested, with no evidence linking it to the request.  

**Unresolved Alternatives:**  
- **Equipment handover (d)** may be required due to `company_equipment` being true, but it was not included in the trajectory.  
- **Appointment (a)** is untested, as the request does not explicitly mention it.  

The final draft included **a, e, c, b, f, x**, but **d** and **a** were untested, leading to task failure.
