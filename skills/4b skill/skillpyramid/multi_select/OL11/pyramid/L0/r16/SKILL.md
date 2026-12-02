---
name: multi-select-ol11-r16
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion and Field Accuracy**
---

**Provisional Skill: Onboarding Letter Section Inclusion and Field Accuracy**  

**Supported Rules:**  
1. **Relocation Section (e) is required when `cross_city_move` is true** (observed in trajectory `R16`, where `cross_city_move: true` and section `e` was included).  
2. **Relocation contact field must match reference data** (reference specifies `"relocation_contact": "Jo Vale"`, but the draft incorrectly used `"Chris Lane"`).  

**Evidence for Inclusion:**  
- `cross_city_move: true` (work order flag) directly triggers inclusion of section `e` (per policy).  
- Reference data explicitly defines `relocation_contact` as `"Jo Vale"` (trajectory `R16`, reference).  

**Evidence for Exclusion:**  
- `support_requested: false` does not exclude section `e` (policy allows inclusion regardless of support requests; section `e` was included).  

**Untested Possibility:**  
- Could `relocation_contact` depend on other attributes (e.g., `referral_code` or `benefit_name`)? The reference and draft both use `"Jo Vale"` for `relocation_contact`, but the error in the draft suggests a data entry mistake, not a policy rule.  

**Alternative Explanation:**  
The error in `relocation_contact` (`"Chris Lane"` vs. reference `"Jo Vale"`) is a field value mistake, not a policy violation. Section `e` was correctly included per `cross_city_move: true`, but the field value was incorrect.  

**Unresolved Cases:**  
- Whether `relocation_deadline` is determined by `cross_city_move` or `support_requested` (no evidence in this trajectory).  
- If `handover_method` (e.g., `"courier delivery"`) depends on `company_equipment` (per reference, `company_equipment: true` aligns with `"courier delivery"`).  

**Trajectory ID:** `R16`  
**Observation Cite:** Final draft included section `e` with incorrect `relocation_contact` (reward: 0).
