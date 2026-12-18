---
name: multi-select-ol03-r06
description: |
  Skill: Relocation Support and Training Schedule Inclusion with Appointment Reuse
---

### Skill: Relocation Support and Training Schedule Inclusion  
**Supported Rules:**  
- **Section "e" (Relocation support)** must be added when `support_requested` is true (observed as true in the request).  
- **Section "c" (Training schedule)** is required when `cohort_training` is true (observed as true).  
- **Appointment (a)** is now delegated to the canonical `appointment-requirement` skill via reuse.  

**Excluded Possibilities:**  
- **Section "y" (Anniversary benefit)** remains excluded due to lack of policy linkage.  
- **Sections "d" (Equipment handover)** and **"f" (Remote access)** remain unresolved.  

**Trajectory Evidence:**  
- Step 1: "a" rewarded (now handled by reuse).  
- Step 2: "c" added but no reward.  
- Step 3: "y" rewarded (incorrectly included).  
- Step 4: Submission failed due to missing "e".  

**Workflow Adjustments:**  
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]  
Add section "c" when `cohort_training` is true  
Add section "e" when `support_requested` is true  

**Verification:**  
Confirm presence of section 'a' via reuse reference and sections 'c'/'e' based on conditions  

**Constraints:**  
- "a" must be included via reuse  
- "e" and "c" depend on their respective facts  
- "y", "d", and "f" remain excluded unless policy clarifies
