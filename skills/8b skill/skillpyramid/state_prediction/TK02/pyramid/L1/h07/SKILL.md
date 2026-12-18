---
name: state-prediction-tk02-h07
description: |
  Skill: Valve Delta Rules from Trajectory H07 with reuse of shared delta vectors
---

### Skill: Valve Delta Rules from Trajectory H07

**Supported Rules:**

1. **Valve V1**  
   - **Comparison: EQUAL (A = B)**  
     - Delta vector: `[+1, 0, 0, -1]`  
     - *Effect*: Increases tank A by 1, decreases tank D by 1.  
   - **Comparison: HIGH (A > B)**  
     - Delta vector: `[-1, 0, -1, +1]`  
     - *Effect*: Decreases tanks A and C by 1, increases tank D by 1.  
   - **Comparison: LOW (A < B)**  
     - [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW (A < B) | provides: V1 LOW delta]  

2. **Valve V2**  
   - **Comparison: HIGH (B > C)**  
     - Delta vector: `[-1, 0, 0, 0]`  
     - *Effect*: Decreases tank A by 1.  
   - **Comparison: LOW (B < C)**  
     - [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW (B < C) | provides: V2 LOW delta]  

3. **Valve V3**  
   - **Comparison: LOW (C < D)**  
     - [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW (C < D) | provides: V3 LOW delta]  

**Unresolved Cases:**  
- **V1 HIGH (A > B)** and **V2 HIGH (B > C)**: No evidence from trajectory H07.  
- **V3 EQUAL (C = D)** and **V3 HIGH (C > D)**: No evidence.  

**Observations:**  
- The rules are derived from the specific steps in trajectory H07.  
- The delta vectors for V1 and V3 include non-connected tank changes (e.g., D for V1, A for V3), which may reflect unexplained system behavior.  
- The rule for V2 (HIGH) only affects tank A, suggesting a possible dependency on tank A's state.  

**Note:** This skill applies only to the conditions tested in H07. Other scenarios may require additional data.
