---
name: multi-select-ol10-r20
description: |
  **Skill: Onboarding Section Selection Based on Employee Attributes**
---

**Skill: Onboarding Section Selection Based on Employee Attributes**

**Supported Rules:**
1. **Include "Training schedule" (c)** when `cohort_training` is true (employee attends cohort training).  
   - *Evidence*: The initial request explicitly states the employee will attend cohort training (`cohort_training = true`).  
   - *Observation*: Section `c` was omitted in the trajectory, leading to a failed task.  

2. **Include "Relocation support" (e)** when `support_requested` is true (employee requested relocation support).  
   - *Evidence*: The initial request specifies the employee has requested relocation support (`support_requested = true`).  
   - *Observation*: Section `e` was not added in the trajectory, contributing to the task failure.  

3. **Avoid "Remote access" (f)** if `normally_remote` is false (employee works on-site).  
   - *Evidence*: The employee works on-site (`normally_remote = false`), so remote access is unnecessary.  
   - *Observation*: Section `f` was added unnecessarily in the trajectory.  

4. **Avoid "Referral award" (x)** unless explicitly tied to the request (no policy linkage).  
   - *Evidence*: No fact or policy links `support_requested` or other attributes to `x`.  
   - *Observation*: Section `x` was added without justification.  

**Unresolved Alternatives:**  
- **"Equipment handover" (d)**: Not required since `company_equipment = false`.  
- **"Anniversary benefit" (y)**: No evidence or policy connects this to the request.  

**Trajectory Analysis:**  
The trajectory added sections `a`, `b`, `f`, and `x`, but omitted `c` and `e`, which are mandated by the facts. The inclusion of `f` and `x` was unsupported, leading to a failed task.  

**Conclusion:**  
The correct sections are `a` (Appointment), `b` (Onboarding contact), `c` (Training schedule), and `e` (Relocation support). Sections `f` and `x` should be excluded. This aligns with the facts and policy, ensuring all required conditions are met.
