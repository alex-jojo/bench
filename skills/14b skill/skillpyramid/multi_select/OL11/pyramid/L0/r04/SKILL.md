---
name: multi-select-ol11-r04
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
When an employee is moving from another city (`cross_city_move = true`), the **Relocation support** section (`e`) must be included regardless of whether they requested support (`support_requested`). This is supported by the trajectory where `cross_city_move` was true but `support_requested` was false, and the correct response would have included `e` (not added in the example).  

**Observations:**  
- The trajectory included `cross_city_move = true` and `company_equipment = true`, which required **Equipment handover** (`d`) and **Relocation support** (`e`).  
- **Training schedule** (`c`) was required due to `cohort_training = true`.  
- **Onboarding contact** (`b`) is likely a mandatory section for all onboarding workflows (not explicitly tested in this case).  

**Unresolved Alternatives:**  
- The inclusion of **Referral award** (`x`) and **Anniversary benefit** (`y`) in the example was untested and not supported by the facts. The evidence rules these out as irrelevant here.  
- **Remote access** (`f`) was added but not rewarded, suggesting it may not be required when `normally_remote = false`.  

**Applicability:**  
- Always include `d` (equipment handover) when `company_equipment = true`.  
- Always include `e` (relocation support) when `cross_city_move = true`.  
- Include `c` (training schedule) when `cohort_training = true`.  
- Include `b` (onboarding contact) as a standard requirement unless explicitly excluded by policy.  

**Trajectory IDs & Evidence:**  
- `R04` confirms `cross_city_move = true`, `cohort_training = true`, and `company_equipment = true`.  
- The example failed to include `b`, `c`, and `e`, which were required.
