---
name: state-prediction-tk01-h12
description: |
  Skill: Valve Behavior Based on Trajectory H12
---

### Skill: Valve Behavior Based on Trajectory H12

**Supported Rules:**
- **V1 (A-B):** When A < B (LOW), the change vector is **[-1, +1, -1, 0]**.  
  - Example: Step 3 and 4 (A=2→1, B=5→6, C=9→8, D=8→8).  

- **V2 (B-C):**  
  - **LOW (B < C):** Change vector **[0, -1, +1, -1]**.  
    - Example: Step 2 (B=6→5, C=8→9, D=9→8).  
  - **EQUAL (B = C):** Change vector **[0, 0, +1, 0]**.  
    - Example: Step 5 (C=7→8).  

- **V3 (C-D):** When C = D (EQUAL), change vector **[0, 0, 0, +1]**.  
  - Example: Step 1 and 6 (D=8→9).  

**Unresolved Cases:**  
- **V1 (HIGH, EQUAL):** No observed data (e.g., A > B or A = B).  
- **V2 (HIGH):** No observed data (B > C).  
- **V3 (HIGH, LOW):** No observed data (C > D or C < D).  

**Observations from H12:**  
- V1's LOW case affects C (unlike other valves, which only modify their assigned tanks).  
- V2's LOW case reduces D, suggesting indirect effects on non-assigned tanks.  
- V3's EQUAL case consistently increases D.  

**Caveat:** A single trajectory cannot confirm universal rules. For example, V1’s effect on C may be unique to this case. Further testing is needed for untested comparison cases.
