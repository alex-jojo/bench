---
name: multi-select-ol10-r09
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
- **Sections a, b, and d are required** when their corresponding fields (position/start_date, contact details, handover method/date) are present in the work order. This was confirmed by the rewarded steps in trajectory **R09** where these sections were correctly appended.  
- **Cohort training (cohort_training: true)** and **company equipment (company_equipment: true)** may trigger additional required sections (e.g., training details or equipment allocation), but these were **not tested** in this episode. The draft omitted sections related to these flags, leading to task failure.  
- **Cross-city move (cross_city_move: false)** and **relocation support (support_requested: false)** likely exclude relocation-related sections, as no such sections were included.  

**Unresolved Alternatives:**
- Whether sections for **cohort training** (e.g., training_session/TR-3924, training_date) or **company equipment** are required remains untested. The evidence does not rule out their inclusion but also does not confirm it.  
- The absence of sections for **normally_remote** (true) or **referral_code** (REF-5177) in the draft may indicate they are not required, but this is not definitively established.  

**Caveats:**
- A single example (R09) cannot establish universal rules. For instance, sections a, b, d might be required in other contexts even without their fields.  
- The failure in R09 suggests missing sections (e.g., training or equipment) were required, but this is inferred from the task outcome, not explicit policy.  

**Trajectory Evidence:**
- **R09**: Sections a, b, d were rewarded but task failed, implying other sections (e.g., training, equipment) were missing.  
- **Flags**: cohort_training and company_equipment (true) may correlate with untested required sections.
