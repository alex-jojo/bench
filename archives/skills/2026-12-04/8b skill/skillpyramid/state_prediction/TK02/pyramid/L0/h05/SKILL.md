---
name: state-prediction-tk02-h05
description: |
  Skill: Valve Impact Rules for Comparison States
---

### Skill: Valve Impact Rules for Comparison States

#### Supported Rules
1. **Valve V2 (B and C):**
   - **HIGH (B > C):** All tanks change by **[-1, 0, 0, 0]**.  
     *Example:* From `[7,10,7,7]` to `[6,10,7,7]` (B remains unchanged, A decreases by 1).  
   - **EQUAL (B = C):** No data provided.  
   - **LOW (B < C):** No data provided.  

2. **Valve V3 (C and D):**
   - **EQUAL (C = D):** All tanks change by **[-1, -1, +1, 0]**.  
     *Example:* From `[6,10,7,7]` to `[5,9,8,7]` (A and B decrease by 1, C increases by 1).  
   - **HIGH (C > D):** All tanks change by **[0, 0, +1, 0]**.  
     *Example:* From `[5,9,8,7]` to `[5,9,9,7]` (C increases by 1).  
   - **LOW (C < D):** No data provided.  

3. **Valve V1 (A and B):**  
   *No data provided to infer rules. Untested possibility.*  

#### Applicability
- **V2's HIGH case** is validated by the first step in trajectory H05.  
- **V3's EQUAL and HIGH cases** are validated by steps 2–4 in trajectory H05.  
- **V2's EQUAL/LOW and V3's LOW cases** remain untested and require further observation.  

#### Unresolved Cases
- **V1's rules** are entirely untested.  
- **V2's EQUAL/LOW and V3's LOW** comparisons are not covered by the provided trajectory.  

#### Evidence
- Trajectory H05 confirms V2's HIGH and V3's EQUAL/HIGH rules.  
- The final state `[5,9,10,7]` matches the goal, validating the cumulative effect of the steps.  

#### Notes
- Changes are applied simultaneously to all tanks, even if they are not directly connected to the opened valve.  
- Negative values are clamped to zero (not observed in the trajectory).  
- The skill does not generalize to untested cases (e.g., V1 or other comparisons).
