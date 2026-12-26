---
name: multi-select-ol10-r13
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Established Rules from Observations (R13):**  
- **Always Include:**  
  - `a` (Appointment) and `b` (Onboarding contact) are required for all onboarding workflows, regardless of specific employee conditions.  
  - `x` (Referral award) and `y` (Anniversary benefit) are included in this case, though their direct dependency on the observed facts (e.g., `cross_city_move`, `support_requested`) remains unresolved.  

**Untested Possibilities:**  
- **Relocation support (e)** was not added despite `cross_city_move` and `support_requested` being true. This suggests the policy may not require `e` under these conditions, but this remains unconfirmed without further evidence.  
- **Training schedule (c)** and **Equipment handover (d)** were omitted. Since `cohort_training` is false and `company_equipment` is true, their exclusion might align with policy, but this is not definitively proven here.  

**Excluded Alternatives:**  
- **Remote access (f)** and **Referral award (x)** were not ruled out by the evidence. The inclusion of `x` in this case does not confirm it is always required.  

**Unresolved Cases:**  
- The inclusion of `x` and `y` may depend on factors unrelated to the observed facts (e.g., organizational defaults or unrelated employee attributes).  
- A single example cannot confirm whether `e` is conditionally required or optional.  

**Actionable Guidance:**  
Add `a` and `b` for all onboarding tasks. For other sections, prioritize testing `e` when `cross_city_move` and `support_requested` are true, and evaluate `x`/`y` against broader policy contexts.
