---
name: multi-select-ol07-r12
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Section "d" is required when `support_requested` is true.**  
   - *Evidence:* The work order flags `support_requested` as true, but the final draft omitted section "d". Section "e" (relocation-related) was included but contained an error in `relocation_contact` (used "Chris Lane" instead of the reference value "Pat North"). This suggests the policy may tie relocation sections to `support_requested`, but the exact mapping is unresolved.  
   - *Unresolved Alternative:* Section "e" might be required independently of `support_requested`, but its inclusion here was flawed.  

2. **Section "e" requires `relocation_contact` and `relocation_deadline` fields to match the reference.**  
   - *Evidence:* The draft included section "e" with incorrect `relocation_contact` ("Chris Lane" vs. reference "Pat North"), resulting in a reward of 0 for that step.  

**Excluded Possibility:**  
- Section "e" is not required when `support_requested` is false.  
  - *Ruled Out:* The episode included section "e" despite `support_requested` being true, indicating it may be conditionally required.  

**Unresolved Cases:**  
- Whether `support_requested` directly triggers section "d" or if other attributes (e.g., `cross_city_move`) are involved.  
- Whether section "e" is a valid replacement for "d" or if both are required when `support_requested` is true.  

**Trajectory Reference:**  
- Episode R12: Section "e" was written with incorrect data, and section "d" was omitted, contributing to `task_success` being false.  

This skill applies to cases where `support_requested` is true, but further testing is needed to resolve conflicts between sections "d" and "e".
