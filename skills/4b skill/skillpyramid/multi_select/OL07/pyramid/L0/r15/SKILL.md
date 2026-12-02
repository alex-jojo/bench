---
name: multi-select-ol07-r15
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Cross-City Move (true):** Include **section e** (relocation details) and **section f** (access slot).  
   - Evidence: `cross_city_move: true` in the work order, and **section e** (relocation_contact and relocation_deadline) was included in the final draft.  
   - **Section f** (access_slot) was included, aligning with `normally_remote: true` (employee works remotely).  

2. **Normally Remote (true):** Include **section f** (access_slot).  
   - Evidence: `normally_remote: true` and **section f** was added with the correct access slot date (`2027-06-28 09:30 UTC`).  

3. **Always Required Sections:**  
   - **Section a** (position and start_date) and **section b** (contact_name and contact_email) are always required, regardless of attributes.  
   - Evidence: These sections were included in the final draft, even though `support_requested: false` and `cohort_training: false`.  

**Excluded Possibilities:**  
- **Section d** (training details) was not included, despite `cohort_training: false`.  
  - **Rule:** If `cohort_training: false`, **section d** is not required.  
  - **Evidence:** The final draft omitted **section d**, consistent with `cohort_training: false`.  

**Unresolved Alternatives:**  
- **Support Requested (false):** Does this affect the inclusion of **section e** (relocation details)?  
  - **Evidence:** **Section e** was included despite `support_requested: false`.  
  - **Alternative Explanation:** Relocation details are required for cross-city moves regardless of support requests.  

- **Company Equipment (false):** Does this exclude **section c** (equipment details)?  
  - **Evidence:** **Section c** was not included in the final draft.  
  - **Rule:** If `company_equipment: false`, **section c** is not required.  

**Key Observations:**  
- The final draft included **sections a, b, e, f** (4 sections), matching the required sections based on `cross_city_move: true` and `normally_remote: true`.  
- **Section d** and **section c** were omitted, aligning with `cohort_training: false` and `company_equipment: false`.  
- **Section f** was included due to `normally_remote: true`, even though the access slot date matched the start_date.  

**Conclusion:**  
The inclusion of sections depends on the employee’s attributes (cross-city move, remote work) and the reference data. Sections related to relocation and remote access are prioritized, while others (training, equipment) are excluded when their corresponding flags are false.
