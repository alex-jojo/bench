---
name: multi-select-ol04-r17
description: |
  Provisional Skill for Onboarding Work Order Section Selection
---

### Provisional Skill for Onboarding Work Order Section Selection

**Supported Rules:**  
1. **Add "Appointment" (a)** when the employee starts on a specific date (as in this case, 2027-09-20). This is inferred from the presence of a start date in the request.  
2. **Add "Equipment handover" (d)** if `company_equipment` is true (equipment is issued).  
3. **Add "Training schedule" (c)** if `cohort_training` is true (employee attends training).  
4. **Add "Remote access" (f)** if `normally_remote` is true (employee works remotely).  

**Exclusions from Evidence:**  
- **Do not add "Relocation support" (e)** when both `cross_city_move` is false and `support_requested` is false (employee stays in the same city and did not request support). The trajectory shows adding `e` here led to an incomplete draft, suggesting it was unneeded.  

**Unresolved Alternatives:**  
- The policy does not explicitly require "Onboarding contact" (b) or "Referral award" (x) in this context. Their absence in the draft does not violate the policy, but their necessity in other cases remains unclear.  

**Cited Observations:**  
- Trajectory `R17` failed despite adding `a`, `d`, and `e`. The missing sections `c` (Training schedule) and `f` (Remote access) align with the facts (`cohort_training` = true, `normally_remote` = true).  
- The inclusion of `e` (Relocation support) was incorrect given `cross_city_move` = false and `support_requested` = false.  

**Applicability:**  
This skill applies to cases with a defined start date, equipment issuance, cohort training, and remote work. Alternative explanations (e.g., policy requiring `e` despite no request) are not ruled out but contradicted by the observed failure.
