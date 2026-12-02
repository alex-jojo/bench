---
name: multi-select-ol01-r15
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Established Rules (from observation R15):**  
- **Section 'a' (Position & Start Date)** is required when the work order contains `position` and `start_date` fields. These fields are always present in the reference data.  
- **Section 'b' (Contact Information)** is required when `contact_name` and `contact_email` are provided in the reference data. These fields are also consistently present.  
- **Section 'c' (Training Details)** is required **if** `cohort_training` is `true` (observed here, as `cohort_training: true` in the work order flags).  

**Untested Possibilities:**  
- Whether sections for **relocation support** (e.g., `relocation_contact`, `relocation_deadline`) are required when `cross_city_move: true` **but** `support_requested: false` (this case does not include such sections).  
- Whether **company equipment** sections are omitted when `company_equipment: false` (no evidence of such sections in this example).  
- Whether **remote work** sections are excluded when `normally_remote: false` (no such sections were written here).  

**Unresolved Alternatives:**  
- The policy allows sections to depend on **at most two attributes**. This example only tests `cohort_training` for section 'c', but other sections (e.g., 'a' and 'b') may depend on other combinations of flags (e.g., `normally_remote` or `support_requested`).  
- No evidence confirms whether sections are **always** required (e.g., 'a' and 'b') or conditionally required under other scenarios.  

**Conclusion:**  
In this instance, sections 'a', 'b', and 'c' were included based on the presence of `position`, `start_date`, `contact` details, and `cohort_training: true`. Other sections (e.g., relocation, equipment) were excluded due to `support_requested: false` and `company_equipment: false`, but this does not rule out their inclusion under different flag combinations.
