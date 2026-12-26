---
name: state-prediction-tk09-h09
description: |
  Skill: Valve Action Effects Based on Trajectory H09
---

### Skill: Valve Action Effects Based on Trajectory H09

**Supported Rules:**
1. **V3 (C < D)**: When C is LOW relative to D, opening V3 decreases A by 1 and increases D by 1 (e.g., steps 1, 2, 5, 6 of H09).  
2. **V2 (B > C)**: When B is HIGH relative to C, opening V2 increases B by 1, decreases C by 1, and increases D by 1 (e.g., steps 3, 4, 8 of H09).  
3. **V1 (A < B)**: When A is LOW relative to B, opening V1 decreases B by 1 and decreases C by 1 (e.g., step 7 of H09).  

**Unresolved Cases:**
- Other comparison cases (HIGH, EQUAL) for V1, V2, and V3 are untested in this trajectory.  
- No evidence rules out alternative delta vectors for unobserved scenarios.  

**Observations from H09:**  
- V3’s effect on A and D when C < D is confirmed.  
- V2’s simultaneous changes to B, C, and D when B > C are confirmed.  
- V1’s impact on B and C when A < B is confirmed.  

**Note:** A single trajectory cannot establish universal rules. These conclusions apply only to the observed cases in H09.
