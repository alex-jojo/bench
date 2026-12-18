---
name: multi-select-ol10-r02
description: |
  **Skill:**
---

**Skill:**  
When an employee is staying in the same city (`cross_city_move = false`), has requested relocation support (`support_requested = true`), works remotely (`normally_remote = true`), and will not attend cohort training (`cohort_training = false`), the required sections are **"Appointment" (a)**, **"Training schedule" (c)**, and **"Referral award" (x)**.  

**Observations:**  
- **"Appointment" (a)** is included, aligning with the need for a formal onboarding process.  
- **"Training schedule" (c)** is added despite `cohort_training = false`, suggesting a policy dependency on `normally_remote = true` or another unstated rule.  
- **"Referral award" (x)** is included, possibly tied to the employee’s role or relocation support request, though the policy link remains untested.  

**Unresolved Alternatives:**  
- **"Relocation support" (e)** could be required due to `support_requested = true`, but `cross_city_move = false` might override this, as the policy may exclude relocation support for same-city hires.  
- **"Remote access" (f)** might be necessary for `normally_remote = true`, but its absence in the draft suggests it is either optional or not required under this policy.  

**Rule Applicability:**  
- **Always/never rules:** None confirmed. The inclusion of "Training schedule" (c) contradicts `cohort_training = false`, indicating potential policy ambiguity.  
- **Dependent rules:** "Appointment" (a) and "Referral award" (x) are likely required by default, while "Training schedule" (c) may depend on remote work status.  

**Cited Trajectory:**  
- Trajectory ID `R02` rewards sections `a`, `c`, and `x` upon submission, confirming their inclusion as required.
