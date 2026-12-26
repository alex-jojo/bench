---
name: multi-select-ol05-r15
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  
The observations establish that the letter must include **sections a, b, e, and f** for the given work order. These sections are required due to the following conditions:  
- **cross_city_move** (true) and **support_requested** (true) necessitate **section e** (relocation_contact and relocation_deadline).  
- **normally_remote** (true) and **access_slot** (provided in the reference) require **section f** (access_slot).  
- **position** (Project Analyst) and **start_date** (2027-07-12) are universally required, hence **section a**.  
- **contact_name** and **contact_email** (Casey Moss and casey.moss@example.org) are explicitly required for communication, necessitating **section b**.  

**Rules Established**:  
- **Section a** (position/start_date) is **always required** regardless of remote status.  
- **Section e** (relocation info) is **required** when **cross_city_move** and **support_requested** are true.  
- **Section f** (access_slot) is **required** when **normally_remote** is true.  
- **Section b** (contact details) is **always required** for onboarding.  

**Unresolved Alternative**:  
- Whether **section a** (position/start_date) is required even if the employee is **normally_remote** (e.g., if the position is not explicitly tied to the employee). The trajectory includes section a, but this could be an untested possibility if the position were not explicitly provided.  

**Evidence Rules Out**:  
- **Duplicate sections** (e.g., section a added twice) are invalid, as the draft must contain **exactly one copy** of each required section. The duplicate section a in the final draft invalidates the task_success.  

**Preserved Alternatives**:  
- The inclusion of **section d** (training-related fields) or **section c** (handover_method) is untested, as the reference data includes these fields but the trajectory omits them. This could depend on whether training or handover details are required by policy.  

**Trajectory ID**: R15, steps 1–6.  
**Key Observations**:  
- The first four steps correctly append sections a, b, e, f with valid fields.  
- The duplicate section a (step 5) fails due to duplication, earning 0 reward.  
- Submission (step 6) is valid but results in **task_success: false** due to the duplicate.
