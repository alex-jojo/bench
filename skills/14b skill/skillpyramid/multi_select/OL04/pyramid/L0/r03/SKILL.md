---
name: multi-select-ol04-r03
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Section "a" (Appointment):** Always required for onboarding tasks, regardless of specific employee conditions.  
- **Section "c" (Training schedule):** Required even if cohort training is not attended, as the employee may need alternative training arrangements.  
- **Section "f" (Remote access):** Required when the employee usually works on-site (`normally_remote = false`), possibly to set up hybrid access.  
- **Section "x" (Referral award):** Included in the successful draft, though its direct linkage to the facts is unclear. May be a policy-mandated addition under unspecified conditions.  

**Exclusions Based on Evidence:**  
- **Section "e" (Relocation support):** **Not required** despite `support_requested = true`, because `cross_city_move = false`. The policy likely ties relocation support to cross-city moves, not general requests.  

**Unresolved Alternatives:**  
- **Section "x" (Referral award):** No explicit policy links it to the given facts. Its inclusion may depend on unstated rules (e.g., always added for new hires) or could be an error.  
- **Section "d" (Equipment handover):** Not added, though `company_equipment = true`. This may indicate a policy exception or an untested scenario.  

**Trajectory Context:**  
- In **R03**, the draft `["a", "c", "f", "x"]` succeeded, confirming these sections align with the policy.  
- The exclusion of "e" and "d" suggests they are conditionally excluded by `cross_city_move = false` and `company_equipment = true`, respectively, or by untested policy rules.  

**Note:** A single example cannot confirm universal rules. Further testing is needed to validate assumptions about sections "x" and "d."
