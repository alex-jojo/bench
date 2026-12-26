---
name: multi-select-ol12-r16
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include "Appointment" (a)** and **"Onboarding contact" (b)** for all onboarding tasks.  
- **Include "Relocation support" (e)** if `support_requested` is true.  
- **Include "Remote access" (f)** if `normally_remote` is true.  
- **Exclude "Training schedule" (c)** when `cohort_training` is false.  
- **Exclude "Equipment handover" (d)** when `company_equipment` is false.  
- **Exclude "Referral award" (x)** and **"Anniversary benefit" (y)** unless explicitly tied to the request (not applicable here).  

**Observations from Trajectory R16:**  
- `support_requested` = true → **e** is required (correctly added, but reward = 0 suggests a possible duplicate or misalignment in reward logic).  
- `normally_remote` = true → **f** is required (not added, leading to task failure).  
- `cohort_training` = false → **c** is excluded (added erroneously, reward = 1 but likely incorrect).  
- **x** and **y** are unrelated to the request (added erroneously).  

**Unresolved Alternatives:**  
- The reward for **e** being 0 may indicate a policy conflict (e.g., e is required but not rewarded due to prior inclusion or policy nuance).  
- The exclusion of **f** (remote access) despite `normally_remote` = true may depend on untested policy details (e.g., whether remote access is only required for hybrid roles).  

**Evidence:**  
- Trajectory R16: Steps 1–3 added **a**, **b**, **c** (rewarded, but **c** is likely incorrect).  
- Step 4 added **e** (reward 0, but factually correct).  
- Steps 5–6 added **x**, **y** (unrelated to facts, leading to task failure).  
- Outcome: Task failed due to incorrect inclusions (**c**, **x**, **y**) and omission of **f**.  

**Conclusion:**  
Always include **a**, **b**, **e** when `support_requested` is true, and **f** when `normally_remote` is true. Exclude **c**, **d**, **x**, **y** unless explicitly required by the request.
