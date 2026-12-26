---
name: multi-select-ol09-r10
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules & Observations**  
- **Appointment (a)** is included in all cases observed (trajectory R10). This suggests it may be a mandatory section for onboarding, regardless of specific employee conditions.  
- **Training schedule (c)** was added despite `cohort_training` being false. This indicates that the name of the section does not necessarily dictate its inclusion, and other policy factors (e.g., start date or role-specific requirements) might trigger its inclusion.  
- **Referral award (x)** and **Anniversary benefit (y)** were included in this case. While the initial request does not explicitly mention referrals or anniversaries, their inclusion suggests these sections might be part of a standard onboarding package or triggered by implicit company policies not detailed in the facts.  

**Excluded Possibilities**  
- **Relocation support (e)** was not added, consistent with `support_requested` being false. The evidence rules out its inclusion here.  
- **Equipment handover (d)** was not added, though `company_equipment` is true. This remains an unresolved alternative; the evidence does not confirm whether this section is conditionally excluded or simply untested in this scenario.  

**Unresolved Alternatives**  
- The inclusion of **Training schedule (c)** when `cohort_training` is false and the exclusion of **Equipment handover (d)** when `company_equipment` is true require further validation. A single example cannot establish universal rules.  

**Cited Trajectory**  
- Trajectory R10 (task_success: true) confirms the selection of sections `a`, `c`, `x`, `y` under the given facts.
