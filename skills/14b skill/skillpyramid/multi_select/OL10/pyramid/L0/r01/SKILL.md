---
name: multi-select-ol10-r01
description: |
  Provisional Skill: Relocation Section Inclusion Based on Cross-City Move
---

### Provisional Skill: Relocation Section Inclusion Based on Cross-City Move

**Observations from Trajectory R01**  
- When `cross_city_move` is **true**, the relocation section (**e**) is included in the draft. This section contains fields `relocation_contact` and `relocation_deadline` from the work order.  
- Sections **a** (position/start date) and **b** (contact details) are always included regardless of flags, as they were written in this episode and no evidence suggests conditional logic applies to them.  

**Untested Possibilities**  
- Whether sections related to **training** (e.g., `training_session`, `training_date`) or **handover** (`handover_method`, `access_slot`) are required when `cohort_training` is **false** or `normally_remote` is **true**. These fields exist in the reference data but were not included in the draft, leaving their inclusion rules unresolved.  
- The role of `support_requested` in excluding or including sections (e.g., relocation support details).  

**Evidence-Ruled-Out Cases**  
- The inclusion of **company equipment** sections (if any) is not required when `company_equipment` is **false**, as no such section was written in this episode.  
- Sections for **referral codes** or **benefits** (e.g., `referral_code`, `benefit_name`) are not universally required, as they were absent in this draft despite being in the reference data.  

**Limitations**  
This episode cannot establish *always/never* rules for sections unrelated to `cross_city_move`. Alternative explanations (e.g., missing sections due to incomplete reference data or policy gaps) remain possible. Further episodes with varying flag combinations are needed to confirm these patterns.  

**Cited Trajectory**  
- R01: `cross_city_move=true`, sections **a**, **b**, **e** included; task failed due to missing sections (e.g., training/handover).
