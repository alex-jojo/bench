---
name: multi-select-ol03-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The observations establish that **cohort_training = true** (employee attends training) and **cross_city_move = false** (no relocation) directly determine the inclusion of **section c** (training details) and exclusion of **section e** (relocation-related fields). The inclusion of **section f** (access slot) aligns with **normally_remote = true**, as the employee’s remote work status is explicitly tied to the access slot timing.  

**Supported Rules:**  
- **Cohort training** (cohort_training = true) **requires section c** (training_session and training_date).  
- **Cross-city move** (cross_city_move = false) **excludes section e** (relocation fields like handover_method or relocation_deadline).  
- **Normally remote** (normally_remote = true) **necessitates section f** (access_slot).  

**Untested Possibility:**  
The **company_equipment = true** (issued equipment) does not explicitly trigger any section in the final draft, leaving open whether this attribute influences sections like **section g** (equipment details) or other unobserved fields.  

**Unresolved Alternative:**  
While **support_requested = false** (no relocation support) aligns with the exclusion of section e, the absence of a section for equipment (company_equipment) could theoretically be addressed by **section g**, but this remains unverified in the trajectory.  

**Evidence Cited:**  
- **Trajectory ID R01**: Sections a, b, c, d, f are included, with e omitted.  
- **Final Draft**: Section c (training) and f (access slot) are present, e is absent.  
- **Work Order Flags**: cohort_training = true, cross_city_move = false, normally_remote = true.
