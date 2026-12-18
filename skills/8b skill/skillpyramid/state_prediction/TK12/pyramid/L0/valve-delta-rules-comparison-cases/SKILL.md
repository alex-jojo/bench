---
name: valve-delta-rules-comparison-cases
description: |
  Skill to determine four-tank delta vectors for valves based on comparison cases between connected tanks (A-B, B-C, C-D). Applies deltas to all tanks simultaneously and clamps levels to zero.
---

### Skill: Valve Delta Rules for Comparison Cases

**Purpose**  
Determine delta vectors for valves V1 (A-B), V2 (B-C), V3 (C-D) based on comparison cases (HIGH, EQUAL, LOW) between connected tanks. Applies deltas to all four tanks simultaneously, clamping to zero if negative.

**When to Use**  
When a valve is opened once, and the comparison case (HIGH, EQUAL, LOW) between its connected tanks is determined from the initial state.

**Inputs / Expected Context**  
- Initial water levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case derived from initial levels (HIGH, EQUAL, LOW)  

**Workflow**  
1. **Determine Comparison Case**:  
   - For V1: Compare A and B  
   - For V2: Compare B and C  
   - For V3: Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right  

2. **Select Delta Vector**:  
   - **V1 (A-B)**:  
     - LOW (A < B): [-1, 0, 0, 0]  
     - EQUAL (A = B): [-1, 0, 0, 0] (observed in multiple trajectories)  
     - HIGH (A > B): [-1, 0, +1, -1] (observed in H02, H08, H10)  
   - **V2 (B-C)**:  
     - HIGH (B > C): [1, -1, 0, -1] (observed in H02, H07, H10)  
     - EQUAL (B = C): [0, 0, 0, 0] (observed in H01, H04)  
     - LOW (B < C): [0, 0, +1, -1] (observed in H02, H09, H15)  
   - **V3 (C-D)**:  
     - HIGH (C > D): [0, +1, -1, 0] (observed in H01, H04, H07, H10)  
     - EQUAL (C = D): [0, 0, +1, 0] (observed in H01, H05, H07)  
     - LOW (C < D): [0, 0, 0, +1] (hypothesized in H05, H19)  

3. **Apply Delta Simultaneously**:  
   - Update all four tanks:  
     `next_state[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero  

**Verification**  
- Confirm the comparison case matches the initial state.  
- Validate delta vector aligns with observed examples in trajectories (e.g., H01, H02, H04).  
- Ensure all four tanks are updated simultaneously.  

**Constraints / Guardrails**  
- Assumes comparison cases are correctly determined.  
- Applies deltas to all four tanks regardless of valve connection (e.g., V1 affects C/D).  
- Unresolved cases (e.g., V1 HIGH, V2 EQUAL, V3 LOW) are not tested and may vary.  
- Trajectory anomalies (e.g., H03's Step 6) suggest potential data inconsistencies.  

**Output**  
- Updated water levels [A, B, C, D] after applying the valve's delta vector.
