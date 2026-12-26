---
name: multi-select-ol06-r12
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Observations:**
1. **Relocation Support (e) is required if cross_city_move is true**, regardless of `support_requested`.  
   - *Evidence*: In trajectory R12, `cross_city_move = true` and `support_requested = false`, yet section `e` was added and contributed to task success. This overrides intuitive assumptions about relocation support being conditional on explicit requests.

2. **Equipment Handover (d) is required even when company_equipment is false**.  
   - *Evidence*: Despite `company_equipment = false`, section `d` was added and accepted. This suggests procedural steps (e.g., documenting no equipment issuance) are mandatory, irrespective of equipment status.

3. **Referral Award (x) is conditionally required** based on unobserved factors.  
   - *Observation*: Section `x` was added in R12, but no direct fact (e.g., referral eligibility) was stated in the request. This indicates the policy may tie `x` to implicit criteria (e.g., role type, hiring source) not explicitly defined in the provided facts.

4. **Training Schedule (c) is required when cohort_training is false**.  
   - *Evidence*: In R12, `cohort_training = false`, yet section `c` was added and accepted. This implies training schedules are mandatory unless explicitly excluded by policy (e.g., if training is fully remote or waived).

**Unresolved Alternatives:**
- **Normally_remote (true) and company_equipment (false) do not definitively exclude or require specific sections**. For example, `f` (Remote access) was not added in R12, but its absence cannot be ruled out without further evidence.  
- **Appointment (a) may be required for all onboarding workflows**, but this was not tested in R12 (it was added, but no alternative was rejected).

**Applicability:**  
- Always include `e` if `cross_city_move = true`.  
- Always include `d` regardless of `company_equipment`.  
- Include `c` unless `cohort_training = true` (not tested here).  
- `x` requires further investigation to identify triggering conditions.  

**Cited Trajectory:** R12 (steps 1–5, outcome: task_success).

[reuse skill: universal-appointment-requirement | when: onboarding task initiated | provides: ensure Appointment (a) is included]
