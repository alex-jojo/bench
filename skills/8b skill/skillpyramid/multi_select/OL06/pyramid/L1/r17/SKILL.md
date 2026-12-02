---
name: section-inclusion-rules
description: |
  Determines required sections based on employee attributes, reusing foundational sections from core-employee-details
---

### Section Inclusion Rules  
**Supported Rules:**  
- **Section c** is required if `cohort_training` is true (training details).  
- **Section f** is required if `support_requested` is true (relocation/benefit details).  
- **Sections a, b, d, e** are always required (position, contact info, handover, relocation).  

[reuse skill: core-employee-details | when: sections a and b are needed | provides: position, start date, contact name, email]

**Observations:**  
- The final draft omitted **sections c** (training) and **f** (relocation/benefits), which are mandated by `cohort_training: true` and `support_requested: true`, respectively.  
- The reward of `0` on submission confirms missing required sections, as the draft lacked these.  
- **Section c** (training) was untested in this instance; the evidence does not rule it out for `cohort_training: true`.  
- **Section f** (relocation/benefits) was untested but implied by `support_requested: true`.  

**Unresolved Alternatives:**  
- Could other flags (e.g., `cross_city_move`, `normally_remote`) influence section inclusion? The policy limits dependencies to at most two attributes per section, but this case only tested `cohort_training` and `support_requested`.  
- Could sections c/f be conditionally excluded despite flag values? No evidence supports this; the policy requires inclusion based on flag truth.  

**Trajectory Evidence:**  
- **R17** (ID): Missing sections c/f led to task failure (`task_success: false`).  
- **Rewards:** All written sections (a, b, d, e) were correctly rewarded (`reward: 1`), but missing sections c/f caused the final failure.  

**Caveat:** A single episode cannot confirm universal rules. Further testing is needed to validate if sections c/f are always required for their respective flags.
