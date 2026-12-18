---
name: multi-select-ol06-r15
description: |
  Provisional Skill: Onboarding Section Selection Rules
---

### Provisional Skill: Onboarding Section Selection Rules  
**Supported Rules:**  
1. **Appointment (a)** is required for all onboarding workflows.  
2. **Onboarding contact (b)** is mandatory to establish initial communication.  
3. **Equipment handover (d)** is required when `company_equipment` is true.  
4. **Remote access (f)** is required when `normally_remote` is true.  

**Unresolved Alternatives:**  
- **Training schedule (c)**: The employee is not attending cohort training (`cohort_training` is false), but the policy may still require it as a default. The evidence does not explicitly rule it out, but its inclusion in the trajectory led to task failure, suggesting it may be unnecessary.  
- **Referral award (x)** and **Anniversary benefit (y)**: These are unsupported by the recorded conditions (no mention of referrals or anniversary eligibility). Their inclusion appears untested and likely incorrect.  

**Excluded Possibilities:**  
- **Relocation support (e)**: Not added, but `support_requested` is true. This may indicate a policy gap or an untested rule where relocation support is required regardless of section inclusion.  

**Key Evidence:**  
- `cross_city_move` and `support_requested` are true, but `e` was not added, suggesting the policy may not mandate it.  
- `normally_remote` and `company_equipment` directly justify `f` and `d`.  
- The trajectory’s task failure indicates that adding `c`, `x`, and `y` may violate policy constraints.  

**Untested Possibility:**  
- Whether `training schedule (c)` is required even when `cohort_training` is false. The evidence does not resolve this.  

**Citations:**  
- Trajectory steps 1–4 (sections `a`, `b`, `c`, `d`) align with facts.  
- Steps 5–7 (sections `f`, `x`, `y`) include untested or excluded sections.  
- Final submission failed, indicating incorrect sections were included.
