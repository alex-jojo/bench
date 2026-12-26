---
name: multi-select-ol10-r11
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules (Evidence-Based Inclusions):**  
1. **Relocation Support (e)** is required when `support_requested` is true (observed in step 3, reward 0).  
2. **Remote Access (f)** is required when `normally_remote` is true (observed in step 4, reward 0).  
3. **Training Schedule (c)** is required when `cohort_training` is true (observed in step 2, reward 0).  
4. **Appointment (a)** was rewarded (step 1, reward 1), suggesting it is always required for onboarding workflows, even if not explicitly mentioned in the request.  

**Excluded Possibilities (Evidence Rules Out):**  
- **Referral Award (x)** and **Anniversary Benefit (y)** are not required here, as no facts (e.g., referrals, tenure) justify them. Their inclusion (steps 5–6) likely contributed to task failure.  

**Unresolved Alternatives (Untested):**  
- **Equipment Handover (d)** is required when `company_equipment` is true (not added in the trajectory, leading to task failure).  
- **Onboarding Contact (b)** may be required but was never tested.  

**Critical Error in Trajectory:**  
The draft omitted **d** (Equipment Handover) despite `company_equipment` being true, and included **x** and **y** (unrelated to the facts). This explains the `task_success: false` outcome.  

**Policy Anomaly:**  
Section **y** (Anniversary Benefit) was rewarded (step 6, reward 1) despite no evidence of tenure-related conditions, suggesting a possible misalignment between policy and fact definitions.  

**Actionable Rule:**  
Always include **d** (Equipment Handover) when `company_equipment` is true, and exclude **x**/**y** unless explicitly justified by the request.
