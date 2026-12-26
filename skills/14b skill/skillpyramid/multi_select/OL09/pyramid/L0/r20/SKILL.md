---
name: multi-select-ol09-r20
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Appointment (a)** is always required for onboarding tasks, as it is foundational to the process.  
- **Equipment handover (d)** is required when `company_equipment` is false, even if no equipment is issued (e.g., to document the absence of equipment).  
- **Referral award (x)** is included when `support_requested` is true, regardless of `cross_city_move` status.  

**Observations:**  
- The trajectory confirms `support_requested = true` and `cross_city_move = false`, yet **x** was added, indicating that **x** is not contingent on relocation movement.  
- **d** was added despite `company_equipment = false`, suggesting the policy mandates **d** for all cases where equipment is not issued.  
- **e** (Relocation support) was not added, even though `support_requested = true`, ruling out a direct link between `support_requested` and **e** in this context.  

**Unresolved Alternatives:**  
- The inclusion of **x** (Referral award) when `support_requested = true` may depend on unobserved factors (e.g., a hidden policy linking referrals to relocation support requests).  
- Alternative explanations for **x** could involve `normally_remote = true`, but this is not explicitly tested in the trajectory.  

**Excluded Possibilities:**  
- **e** (Relocation support) is not required when `cross_city_move = false`, even with `support_requested = true`.  
- **f** (Remote access) and **b** (Onboarding contact) are not required based on the provided facts.  

**Cited Trajectory:**  
- IDs: R20  
- Observations: `support_requested = true`, `cross_city_move = false`, `company_equipment = false`, `normally_remote = true`, `cohort_training = false`.
