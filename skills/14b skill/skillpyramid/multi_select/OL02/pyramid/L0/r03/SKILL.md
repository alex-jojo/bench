---
name: multi-select-ol02-r03
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**

1. **Appointment (a) is always required.**  
   - Observed in trajectory `R03` as the first added section. Task success confirms it is a required ID.

2. **Remote access (f) is required when `normally_remote` is true.**  
   - In `R03`, the employee "usually works remotely" (`normally_remote = true`), and `f` was added and rewarded. This aligns with the policy that remote work status triggers this section.

3. **Anniversary benefit (y) is required when `normally_remote` and `company_equipment` are both true.**  
   - In `R03`, both `normally_remote = true` and `company_equipment = true` were true, and `y` was added and rewarded. This suggests a dependency on both conditions, even though the request did not explicitly mention anniversaries.

4. **Relocation support (e) is excluded when `cross_city_move` is false.**  
   - Despite `support_requested = true` in `R03`, `e` was never added because `cross_city_move = false`. The policy explicitly excludes `e` in this case, overriding the request for relocation support.

**Unresolved Alternatives:**  
- The inclusion of `y` (Anniversary benefit) in `R03` may depend on other unobserved conditions (e.g., tenure, role type). No evidence rules out alternative triggers for `y` beyond the combination of `normally_remote` and `company_equipment`.

**Excluded Possibilities:**  
- `d` (Equipment handover) and `c` (Training schedule) were not added. `d` might be excluded because `company_equipment = true` (equipment is issued, but handover may not be required). `c` is excluded because `cohort_training = false`.  

**Policy Note:**  
- Section names (e.g., "Relocation support") do not guarantee inclusion. Always verify against the five facts and catalog dependencies.
