---
name: multi-select-ol02-r10
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules from Trajectory R10:**  
- **Relocation Support Section Required:** When `support_requested` is **true**, a section detailing relocation support (e.g., contact, deadline) must be included. The draft omitted this despite `support_requested: true` and `relocation_contact`/`relocation_deadline` in the reference.  
- **Company Equipment Section Required:** When `company_equipment` is **true**, a section about issued equipment must be included. The draft omitted this despite `company_equipment: true`.  
- **Training Section Required:** When `cohort_training` is **true**, a section with training details (session, date) must be included. The draft omitted this despite `cohort_training: true` and `training_session`/`training_date` in the reference.  

**Evidence for Exclusion:**  
- Sections not tied to the five attributes (e.g., `x` for referral code) are **never required**, even if present in the reference. Section `x` was included but earned 0 reward, confirming it is not part of the required set.  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. No evidence here clarifies which combinations trigger sections (e.g., whether `cross_city_move` and `support_requested` together require a relocation section).  
- The example’s failure does not confirm whether missing sections (e.g., equipment, training) are **always required** or only under specific conditions (e.g., `normally_remote: false`).  

**Actionable Rule:**  
Include sections for **relocation support**, **company equipment**, and **training** when their corresponding flags are **true**. Exclude sections not explicitly tied to the five attributes. Further testing is needed to resolve dependencies involving multiple attributes.
