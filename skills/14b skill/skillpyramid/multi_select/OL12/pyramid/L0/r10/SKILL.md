---
name: multi-select-ol12-r10
description: |
  Provisional Skill: Section Inclusion Based on Work Order Fields
---

### Provisional Skill: Section Inclusion Based on Work Order Fields

**Supported Rules:**
- Sections **a, b, c, d, and f** are **always required** when their corresponding fields are present in the work order.  
  - *Evidence:* In trajectory **R10**, these sections were included and rewarded (observation.reward=1) despite varying flag states (e.g., `cohort_training=true`, `normally_remote=true`). The final draft succeeded (`task_success=true`) with these sections alone.  
  - *Applicability:* These sections depend **only on the presence of their fields** in the work order, not on any of the five attributes (`cohort_training`, `company_equipment`, etc.).  

**Unresolved Alternatives:**
- **Untested possibilities:**  
  - Whether other sections (e.g., equipment issuance, relocation support) are conditionally required based on flags like `company_equipment=true` or `support_requested=true`.  
  - Whether sections might be excluded if their fields are missing (e.g., no `relocation_contact` field would rule out a relocation section).  
- **Evidence ruling out:**  
  - Flags like `cross_city_move=false` and `support_requested=false` did **not exclude** sections a, b, c, d, or f.  
  - The presence of `normally_remote=true` did **not trigger** additional sections (e.g., remote work policies).  

**Conclusion:**  
This episode confirms that sections with explicit fields in the work order are always required. Other conditional rules (e.g., flag-dependent sections) remain untested and require further evidence.
