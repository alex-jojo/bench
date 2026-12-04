---
name: multi-select-ol07-r10
description: |
  Provisional Skill: Section Inclusion Rules
---

### Provisional Skill: Section Inclusion Rules

**Observed Inclusions (Supported by R10):**
- **Section a** (position, start_date) is **always required**.  
  *Evidence:* Present in all successful drafts, regardless of flags.  
- **Section b** (contact details) is **always required**.  
  *Evidence:* Included in R10, with no conditional flags tied to its presence.  
- **Section c** (training session, date) is required when **cohort_training is true**.  
  *Evidence:* R10 has `cohort_training: true` and includes section c.  
- **Section e** (relocation contact, deadline) is required when **support_requested is true**.  
  *Evidence:* R10 has `support_requested: true` and includes section e.  

**Unresolved Alternatives:**
- **Section e** might also be required if **cross_city_move is true**, but this is untested.  
  *Observation:* R10 has `cross_city_move: false` but includes section e due to `support_requested: true`.  
- **Company_equipment** (true in R10) does not trigger any section in this trajectory.  
  *Possibility:* A section for equipment may exist but was not used here, or it is conditionally required based on other attributes (e.g., `normally_remote`).  

**Excluded Possibilities:**
- **Section e** is not required when **support_requested is false** and **cross_city_move is false**.  
  *Evidence:* No such case is observed, but R10 shows inclusion when `support_requested: true`.  

**Limitations:**  
This skill is provisional. A single example cannot confirm universal rules. Further testing is needed to validate conditions like `support_requested: false` with `cross_city_move: true` or to determine if `company_equipment` triggers a section.
