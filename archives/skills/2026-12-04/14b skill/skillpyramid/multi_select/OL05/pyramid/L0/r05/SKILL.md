---
name: multi-select-ol05-r05
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Relocation Section (d):** Required when `support_requested` is true.  
  - *Evidence:* In this episode, `support_requested: true` but the draft lacked section **d** (relocation details). The task failed, suggesting this section was required.  
  - *Unresolved Alternative:* Could `cross_city_move` also influence this? The policy allows up to two attributes per section, but `cross_city_move: false` here. No evidence confirms or denies a combined rule (e.g., `support_requested && cross_city_move`).  

- **Remote Work Section (e):** Required when `normally_remote` is true.  
  - *Evidence:* `normally_remote: true` in this case, but the draft omitted section **e**. Task failure implies this section was needed.  

- **Training Section (c):** Included correctly here (`cohort_training: true`).  
  - *Evidence:* Section **c** was appended with correct fields (`training_session`, `training_date`). Reward: 1.  

- **Company Equipment Section (f):** Excluded when `company_equipment: false`.  
  - *Evidence:* `company_equipment: false` and section **f** was not written. No reward penalty for omission, aligning with the policy.  

- **Access/Handover Section (g):** Possibly required for `handover_method` or `access_slot`.  
  - *Unresolved:* The draft lacked section **g**, but task failure might not isolate this omission. No explicit policy link to flags here.  

**Excluded Possibilities:**  
- No evidence supports that `cross_city_move` alone triggers sections (e.g., relocation).  
- `referral_code` or `benefit_name` in the reference data do not map to required sections in this case.  

**Unresolved Cases:**  
- The exact set of required sections for `normally_remote: true` (e.g., remote work tools, IT setup) is unspecified.  
- Whether `relocation_deadline` or `relocation_contact` in the reference data mandates section **d** even without `cross_city_move` remains untested.  

**Citations:**  
- Trajectory **R05** shows task failure despite correct sections **a**, **b**, and **c**. Missing sections **d** and **e** likely caused the failure.  
- Reward: 1 for sections **a**, **b**, and **c** confirms their inclusion rules were met.  

**Conclusion:**  
Include sections **d** (relocation) when `support_requested: true` and **e** (remote work) when `normally_remote: true`. Avoid sections **f** when `company_equipment: false`. Further testing is needed to clarify dependencies involving `cross_city_move`.
