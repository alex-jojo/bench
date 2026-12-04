---
name: multi-select-ol06-r05
description: |
  Provisional Skill: Section Inclusion Based on Attributes
---

### Provisional Skill: Section Inclusion Based on Attributes

**Observations from Trajectory R05:**
- The draft included sections **a**, **b**, and **e** but failed to complete the task. 
- The work order flags: `cross_city_move: true`, `support_requested: true`, `normally_remote: true`, `company_equipment: false`, `cohort_training: false`.
- Sections **a** (position/start date) and **b** (contact info) were included, likely required for all employees. Section **e** (relocation details) was added due to `cross_city_move: true` and `support_requested: true`.

**Evidence for Required Sections:**
- **Always Required:** Sections **a** and **b** are included in all cases (observed in this episode and implied by policy).
- **Conditionally Required:** Section **e** is required when `cross_city_move: true` and `support_requested: true` (as seen here). Other sections (e.g., training, handover, equipment) may be required based on other flags but were omitted here.

**Unresolved Alternatives:**
- The draft **excluded sections** related to training (`training_session`, `training_date`), handover (`handover_method`, `handover_date`), or equipment (`company_equipment: false`). These may be required under the policy but were not included, leading to task failure.
- The evidence **does not rule out** that other sections (e.g., remote work setup, benefit details) might also be required based on `normally_remote: true` or `benefit_name`.

**Conclusion:**
Include sections **a** and **b** always. Add section **e** when `cross_city_move` and `support_requested` are true. **Test whether other sections (training, handover, equipment, remote setup)** are required based on remaining flags (`cohort_training`, `company_equipment`, `normally_remote`). Avoid assuming exclusivity of section requirements. 

**Trajectory ID:** R05  
**Key Observation:** Missing required sections (likely training/handover) caused task failure despite correct inclusion of relocation details.
