---
name: state-prediction-tk03-h11
description: |
  Skill: Valve Delta Rules from Trajectory H11
---

```markdown
### Skill: Valve Delta Rules from Trajectory H11

**Rules Derived from Trajectory H11:**

1. **Valve V2**  
   - **Comparison: EQUAL (B == C)**  
     - Delta: [ -1, 0, -1, 0 ]  
     - Applies to all tanks (A, B, C, D).  
   - **Comparison: HIGH (B > C)**  
     - Delta: [ 0, 0, 0, +1 ]  
     - Applies to all tanks.  

2. **Valve V3**  
   - **Comparison: LOW (C < D)**  
     - Delta: [ -1, +1, +1, 0 ]  
     - Applies to all tanks.  

3. **Valve V1**  
   - **Comparison: LOW (A < B)**  
     - Delta: [ 0, +1, 0, -1 ]  
     - Applies to all tanks.  

**Applicability Notes:**  
- All deltas apply to all four tanks, regardless of valve assignment, as per the trajectory.  
- The problem statement's claim that only the assigned tanks are affected is contradicted by the example.  

**Unresolved Cases:**  
- No data for **V2 HIGH (B > C)** beyond the second step.  
- No data for **V3 HIGH (C > D)** or **V1 HIGH (A > B)**.  
- No data for **V2 LOW (B < C)** or **V3 EQUAL (C == D)**.  

**Supported Rules:**  
- V2: EQUAL → [-1, 0, -1, 0]; HIGH → [0, 0, 0, +1]  
- V3: LOW → [-1, +1, +1, 0]  
- V1: LOW → [0, +1, 0, -1]  

**Unconfirmed Possibilities:**  
- The delta rules may depend on tank pairs beyond the assigned valve, as seen in the trajectory.  
- The problem's initial assumption about valve effects may be incorrect, as the example shows changes in non-assigned tanks.  
```
