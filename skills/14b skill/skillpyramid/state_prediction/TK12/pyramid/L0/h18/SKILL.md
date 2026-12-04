---
name: state-prediction-tk12-h18
description: |
  Provisional Skill: Valve Operation Effects Based on Tank Comparisons
---

### Provisional Skill: Valve Operation Effects Based on Tank Comparisons

**Observed Rules:**
1. **V1 (A-B):**  
   - If **A > B (HIGH)**, then:  
     - A decreases by 1  
     - B remains same  
     - C increases by 1  
     - D decreases by 1  
   *(Observed in H18 steps 1 and 2)*

2. **V3 (C-D):**  
   - If **C > D (HIGH)**, then:  
     - B increases by 1  
     - C decreases by 1  
     - A and D remain same  
   - If **C = D (EQUAL)**, then:  
     - C increases by 1  
     - A, B, and D remain same  
   *(Observed in H18 steps 3 and 4)*

3. **V2 (B-C):**  
   - If **B > C (HIGH)**, then:  
     - A increases by 1  
     - B decreases by 1  
     - D decreases by 1  
     - C remains same  
   *(Observed in H18 step 6)*

**Applicability:**  
- These rules apply **only when the comparison between the valve's assigned tanks matches the observed condition (HIGH, EQUAL, or LOW)**.  
- **Untested cases:**  
  - V1 when A < B (LOW)  
  - V2 when B < C (LOW) or B = C (EQUAL)  
  - V3 when C < D (LOW)  

**Unresolved Cases:**  
- No evidence rules out alternative effects for untested comparison states (e.g., V1 LOW).  
- The trajectory does not confirm whether changes are deterministic or context-dependent beyond the observed conditions.  

**Evidence Source:**  
- Trajectory H18 (steps 1–6) confirms the rules for the observed comparison states.  
- The goal was not reached (reward 0), but the steps align with the inferred rules.
