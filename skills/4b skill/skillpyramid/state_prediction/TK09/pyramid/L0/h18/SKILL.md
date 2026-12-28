---
name: state-prediction-tk09-h18
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory "H18", the following rules are supported for valve operations:

1. **V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, -1, 0]`  
     *Applies when A < B. Example: [7,9,10,2] → [7,8,9,2].*

2. **V2 (B/C):**  
   - **Comparison: LOW (B < C)** → Delta: `[0, 0, 0, +1]`  
     *Applies when B < C. Example: [7,8,9,2] → [7,8,9,3].*

3. **V3 (C/D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, +1, 0]`  
     *Applies when C > D. Example: [7,8,9,6] → [7,8,10,6].*

**Unverified Cases:**  
- **V1** (HIGH/EQUAL): No steps in the trajectory test these scenarios.  
- **V2** (HIGH/EQUAL): No steps test these.  
- **V3** (LOW/EQUAL): No steps test these.  

**Resolving Ambiguity:**  
The trajectory confirms the rules for V1 (LOW), V2 (LOW), and V3 (HIGH). Other comparison cases remain untested and cannot be inferred. For example, if V3 were opened when C = D (EQUAL), the delta vector is unknown. Similarly, V2’s HIGH or EQUAL cases are unobserved.  

**Conclusion:**  
The skill is grounded in the observed steps, but untested scenarios (e.g., V1 HIGH, V2 EQUAL, V3 LOW) require further evidence to validate. The current rules are consistent with the provided trajectory.
