---
name: multi-select-ol10-r11
description: |
  **Skill:**
---

**Skill:**  
When selecting sections for onboarding, prioritize **"Training schedule" (c)** if `cohort_training` is true, **"Relocation support" (e)** if `support_requested` is true, and **"Remote access" (f)** if `normally_remote` is true. **"Equipment handover" (d)** is required when `company_equipment` is true. Avoid adding **"Referral award" (x)** or **"Anniversary benefit" (y)** unless explicitly tied to the employee's circumstances.  

**Observations:**  
- **c** and **e** were correctly added based on `cohort_training` and `support_requested`.  
- **f** was added due to `normally_remote`, which aligns with policy.  
- **x** and **y** were included without evidence, violating the rule that untested possibilities (like referral awards) are not required.  
- **d** was omitted, which contradicts the policy that `company_equipment` necessitates **d**.  

**Unresolved:**  
The inclusion of **x** and **y** highlights ambiguity in policies for non-core onboarding tasks. While **d** is explicitly tied to equipment, its absence in the draft suggests a possible oversight in the trajectory.
