---
name: multi-select-ol03-r13
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules:**  
- **Sections a, b, c** are required when the work order includes **position/start_date**, **contact details**, and **training session/date** (observed in trajectory R13, steps 1–3). These sections were rewarded (observation.reward = 1) and contributed to the draft, but the task still failed, indicating missing required sections.

**Excluded Possibilities:**  
- **Company equipment sections** (e.g., equipment issuance) are **not required** when `company_equipment = false` (as in R13).  
- **Relocation support sections** are **not required** when `support_requested = false` (R13), even if `cross_city_move = true`.  

**Unresolved Alternatives:**  
- **Relocation-related sections** (e.g., relocation contact, deadlines) may be required when `cross_city_move = true`, but this was **untested** in R13 (the draft omitted these fields).  
- **Handover method/access slot** sections (from reference data) may be required, but their inclusion rules are **undetermined** (no evidence of their necessity or exclusion in R13).  
- **Remote work sections** (e.g., remote setup) may be required when `normally_remote = true`, but this was **untested** in R13.  

**Policy Implication:**  
The policy likely ties section inclusion to specific attributes (e.g., `cross_city_move`, `normally_remote`), but the current evidence only confirms rules for **position**, **contact info**, and **training details**. Other sections require further testing to establish inclusion/exclusion criteria.  

**Citations:**  
- R13: Sections a, b, c were rewarded but task failed (indicating missing sections).  
- R13: `company_equipment = false`, `support_requested = false` (excluded equipment/relocation sections).  
- R13: `cross_city_move = true`, `normally_remote = true` (untested for relocation/remote sections).
