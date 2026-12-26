---
name: multi-select-ol04-r02
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Equipment Handover (d)** is required when `company_equipment` is true (observed in this case; included in the draft but not confirmed as sufficient for success).  
2. **Relocation Support (e)** is required when `support_requested` is true (observed here; excluded from the draft, contributing to task failure).  
3. **Training Schedule (c)** is likely required when `cohort_training` is true (not added in this draft, possibly a missing requirement).  
4. **Remote Access (f)** may be required when `normally_remote` is true (not added here, unresolved).  

**Unresolved Alternatives:**  
- The inclusion of **Appointment (a)** and **Onboarding Contact (b)** in the draft was rewarded but not explicitly tied to any fact in the policy. Their necessity remains unconfirmed.  
- **Anniversary Benefit (y)** and **Referral Award (x)** were added but not linked to any fact in the request, suggesting they may be irrelevant or context-dependent.  

**Excluded Possibilities:**  
- The draft did not include **Relocation Support (e)** despite `support_requested` being true, which the evidence rules out as a valid omission.  
- **Training Schedule (c)** was not added, but `cohort_training` being true suggests it may be required (evidence does not confirm this definitively).  

**Trajectory Citations:**  
- Task failure (`task_success: false`) despite including `d` (Equipment Handover) indicates missing required sections like `e` (Relocation Support) and possibly `c` (Training Schedule).  
- Unrewarded additions of `y` and `x` suggest they are not required by the policy in this context.  

**Conclusion:**  
Always include sections directly tied to confirmed facts (`d` for equipment, `e` for relocation support). Avoid adding sections (`x`, `y`) unless explicitly required by policy. Further evidence is needed to confirm the role of `c` (Training Schedule) and `f` (Remote Access).
