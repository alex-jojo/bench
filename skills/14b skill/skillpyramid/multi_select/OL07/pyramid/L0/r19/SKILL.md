---
name: multi-select-ol07-r19
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability**  
From the trajectory (R19), the following inclusions are confirmed:  
- **Section a (Appointment)** and **b (Onboarding contact)** are required for all new employees, as they were added and rewarded regardless of specific conditions.  
- **Section d (Equipment handover)** is required when `company_equipment` is true (equipment issued).  
- **Section x (Referral award)** and **y (Anniversary benefit)** were included in this case but lack direct factual linkage (e.g., no mention of referrals or anniversaries in the request). These may depend on untested policies or broader contextual rules.  

**Exclusions and Ruled-Out Possibilities**  
- **Section e (Relocation support)** was not added, and `support_requested` is false. This aligns with the policy: if no support is requested, the section is not required.  
- **Section c (Training schedule)** was not added despite `cohort_training` being true. This suggests the training schedule may not be a required section in this context, though further evidence is needed to confirm this as a general rule.  

**Unresolved Alternatives**  
- The inclusion of **x (Referral award)** and **y (Anniversary benefit)** remains unexplained by the given facts. Alternative policies (e.g., automatic inclusion for new hires or based on tenure) may apply but are not confirmed here.  
- **Section c (Training schedule)** might still be required in other scenarios involving `cohort_training`, but this case does not validate or invalidate its necessity.  

**Cited Observations**  
- Trajectory R19: Sections `a`, `b`, `d`, `x`, `y` were rewarded and submitted successfully.  
- Excluded sections `c` and `e` were not added, with `e` excluded due to `support_requested = false`.  

This skill preserves ambiguity where evidence is insufficient and avoids assuming policy based solely on section names.
