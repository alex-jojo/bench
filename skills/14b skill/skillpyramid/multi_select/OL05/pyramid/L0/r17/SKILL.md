---
name: multi-select-ol05-r17
description: |
  Provisional Skill: Section Selection for Onboarding Work Orders
---

### Provisional Skill: Section Selection for Onboarding Work Orders

**Supported Rules and Evidence**  
1. **Relocation Support (Section e)** is required when `support_requested = true` (observed in R17). The trajectory failed to include this, leading to task failure.  
2. **Equipment Handover (Section d)** is required when `company_equipment = true` (observed in R17). This was omitted in the failed trajectory.  
3. **Onboarding Contact (Section b)** is required when `cross_city_move = true` (observed in R17). This was correctly included in the trajectory.  
4. **Training Schedule (Section c)** is **not** required when `cohort_training = false` (observed in R17). Its inclusion in the trajectory was unnecessary.  
5. **Remote Access (Section f)** is **not** required when `normally_remote = false` (observed in R17). Its inclusion was incorrect.  
6. **Appointment (Section a)**, **Referral Award (Section x)**, and **Anniversary Benefit (Section y)** have no direct factual dependencies in this case and were incorrectly added.  

**Unresolved Alternatives**  
- The policy does not explicitly define dependencies for sections **a**, **x**, or **y** in this context. Their inclusion cannot be ruled out without further reference material.  

**Conclusion**  
The correct sections for R17 are **b (Onboarding contact)**, **d (Equipment handover)**, and **e (Relocation support)**. Other sections (a, c, f, x, y) are either unsupported or redundant here. Future tasks should prioritize fact-driven selections and avoid assumptions.  

**Cited Trajectory**: R17 (task_success: false, missing sections d and e).
