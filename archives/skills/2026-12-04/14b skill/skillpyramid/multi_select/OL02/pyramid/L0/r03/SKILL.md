---
name: multi-select-ol02-r03
description: |
  Provisional Skill: Section Inclusion Rules Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Rules Based on Work Order Flags

**Evidence from Trajectory R03:**
- **Required Sections Identified:**  
  - **Section a** (position, start_date) was included but duplicated. The first instance earned a reward, but duplicates do not add value.  
  - **Section b** (contact details) was included and rewarded.  
  - **Section d** (handover method/date) was included and rewarded.  
  - **Section f** (access slot) was included and rewarded.  
  - **Task Failure:** Despite correct sections, the final letter was incomplete, suggesting missing required sections (e.g., relocation support or equipment details).

**Policy-Driven Inclusion Rules:**  
1. **Relocation Support Section (if `support_requested` is true):**  
   - **Evidence:** The work order has `support_requested: true`, but no section for relocation contact/deadline (e.g., "relocation_contact" and "relocation_deadline" from the reference) was included.  
   - **Conclusion:** A section for relocation support is **required** when `support_requested` is true.  

2. **Company Equipment Section (if `company_equipment` is true):**  
   - **Evidence:** `company_equipment: true`, but no section about equipment issuance was included.  
   - **Conclusion:** A section for company equipment is **required** when `company_equipment` is true.  

3. **Remote Work Section (if `normally_remote` is true):**  
   - **Evidence:** `normally_remote: true`, but no section about remote work arrangements was included.  
   - **Conclusion:** A section for remote work policies may be **required** when `normally_remote` is true (untested in this case).  

4. **Training Session Section (if `cohort_training` is false):**  
   - **Evidence:** `cohort_training: false`, but the training session details (`training_session`, `training_date`) were not included in any section.  
   - **Conclusion:** Training details may be **required** regardless of `cohort_training` status (untested).  

**Unresolved Alternatives:**  
- The absence of sections for **relocation support**, **company equipment**, and **remote work** in the final draft suggests these are required under the given flags. However, the policy allows for sections to depend on "at most two" of the five attributes, so combinations (e.g., `support_requested` + `cross_city_move`) might influence inclusion.  

**Actionable Rule:**  
Include **relocation support** and **company equipment** sections when their corresponding flags are true. Avoid duplicates (e.g., section `a` was added twice, but only the first instance is rewarded).  

**Citations:**  
- Trajectory R03: `support_requested: true` (relocation section missing), `company_equipment: true` (equipment section missing), `normally_remote: true` (remote work section untested).  
- Policy: Sections are required based on flags, but combinations of attributes may apply.
