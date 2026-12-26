---
name: multi-select-ol01-r06
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Add "Training schedule" (c)** if `cohort_training` is true (observed in this case).  
- **Add "Remote access" (f)** if `normally_remote` is true (observed here).  
- **Add "Appointment" (a)** and **"Onboarding contact" (b)** as standard for all new hires (no conditional evidence to exclude them).  

**Excluded Cases:**  
- **Exclude "Equipment handover" (d)** when `company_equipment` is false (confirmed here).  
- **Exclude "Relocation support" (e)** when `support_requested` is false (confirmed here).  

**Unresolved Alternatives:**  
- **"Referral award" (x)** was added in this episode but has no direct factual link to the request (no mention of referrals). This may be a spurious inclusion.  
- **"Anniversary benefit" (y)** is unrelated to the initial request and was not tested.  

**Evidence from Trajectory R06:**  
- Reward 1 was given for adding `a` (Appointment) and `c` (Training schedule), suggesting these are required.  
- Reward 0 for `b` (Onboarding contact) and `f` (Remote access) implies they are optional but not excluded.  
- Task failure indicates the draft was incomplete, likely missing required sections or including unneeded ones like `x`.  

**Actionable Insight:**  
Prioritize sections tied to explicit facts (`c`, `f`) and standard onboarding steps (`a`, `b`). Avoid sections without direct policy linkage (e.g., `x`). Revisit if `task_success` depends on untested sections like `d` or `e`.
