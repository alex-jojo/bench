---
name: multi-select-ol05-r16
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**
1. **Relocation Support (e)** is required when `support_requested` is true (observed in trajectory R16, step 5: reward=1).  
2. **Remote Access (f)** may be required when `normally_remote` is true (untested in this case, but plausible as a conditional rule).  
3. **Equipment Handover (d)** is **not required** when `company_equipment` is false (trajectory R16 added d and received reward=1, but task failed, suggesting this inclusion was incorrect).  
4. **Referral Award (x)** and **Anniversary Benefit (y)** are **not required** unless explicitly stated in the request (trajectory R16 added both, but x earned 0 reward and y was unneeded; task failed, indicating exclusion).

**Unresolved Alternatives:**
- **Training Schedule (c)** was added (reward=1) despite `cohort_training` being false. The policy does not clarify whether `c` depends on `cohort_training` or other factors.  
- **Appointment (a)** and **Onboarding Contact (b)** were rewarded (steps 1–2), but their universal applicability is untested.  

**Excluded Possibilities:**
- Sections **x** and **y** are ruled out by the lack of evidence in the request (no mention of referrals or anniversaries).  
- Section **d** is likely excluded when `company_equipment` is false, per the task failure despite its inclusion.  

**Actionable Insight:**  
Always include **e** when `support_requested` is true. Avoid **x** and **y** unless explicitly requested. Test **f** when `normally_remote` is true and **d** only when `company_equipment` is true. Re-evaluate **c** and **a/b** for conditional dependencies.  

**Cited Trajectory:** R16 (steps 1–8, outcome).
