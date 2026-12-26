---
name: state-prediction-tk04-h08
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B comparison):** When A > B (HIGH), applying V1 increases A by 1, decreases C by 1, and increases D by 1. B remains unchanged.  
  *(Trajectory H08 steps 2 and 6 confirm this pattern.)*

- **V2 (B-C comparison):** When B < C (LOW), applying V2 increases D by 1. All other tanks remain unchanged.  
  *(Trajectory H08 steps 4 and 5 confirm this pattern.)*

- **V3 (C-D comparison):** When C < D (LOW), applying V3 increases A by 1, increases C by 1, and decreases D by 1. B remains unchanged.  
  *(Trajectory H08 steps 1 and 3 confirm this pattern.)*

**Unresolved Cases:**  
- No evidence exists for V1 in EQUAL or LOW cases, or for V2/V3 in HIGH or EQUAL cases.  
- The trajectory does not test scenarios where valve actions might fail (e.g., negative deltas leading to zeroing).  

**Applicability:**  
These rules apply strictly to the observed comparison cases in the provided trajectory. Other scenarios require further testing.  

**Citations:**  
- Trajectory H08 steps 1, 2, 3, 4, 5, 6.
