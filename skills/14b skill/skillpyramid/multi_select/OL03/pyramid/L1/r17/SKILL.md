---
name: multi-select-ol03-r17
description: |
  Provisional Skill using rule-based section selection engine
---

### Provisional Skill

**Rule:**  
[reuse skill: section-selection-rule-engine | when: employee facts are available | provides: mapping facts to required sections]

**Observations:**  
- The trajectory added "e" despite `support_requested = false`, establishing that `cross_city_move = true` triggers "e" regardless of support requests.  
- "a" and "b" were added without condition, suggesting they are mandatory for all onboarding workflows.  
- "y" was included, but no fact explicitly justifies it (e.g., tenure, anniversary date). This remains an unresolved alternative.  

**Unresolved Cases:**  
- **Section "c" (Training schedule)** was not added despite `cohort_training = true`. This could indicate a policy that does not require "c" for cohort training, or it may be an untested scenario.  
- **Section "d" (Equipment handover)** was omitted even though `company_equipment = true`. This may reflect a policy that does not require "d" for equipment issuance, or it may be an untested possibility.  

**Evidence Summary:**  
- **Confirmed:** "e" is required for `cross_city_move = true`.  
- **Confirmed:** "a" and "b" are always required.  
- **Unresolved:** "y" and the absence of "c" and "d" suggest policy gaps or untested conditions.  

**Trajectory IDs:** R17 (successful submission with "a", "b", "y", "e").
