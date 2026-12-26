---
name: state-prediction-tk02-h15
description: |
  Skill: Valve Adjustment Rules Based on Tank Comparisons
---

### Skill: Valve Adjustment Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A-B):**  
   - **If A > B (HIGH):** A decreases by 1, B remains unchanged.  
   - **If A == B (EQUAL):** A increases by 1, B remains unchanged.  
   - **If A < B (LOW):** A increases by 1, B remains unchanged.  
   *Evidence:* Steps 1 (equal → A+1), 2 (A > B → A-1), and 7 (A < B → A+1).  

2. **Valve V3 (C-D):**  
   - **If C > D (HIGH):** C decreases by 1, D remains unchanged.  
   - **If C == D (EQUAL):** C increases by 1, D remains unchanged.  
   - **If C < D (LOW):** C decreases by 1, D remains unchanged.  
   *Evidence:* Step 4 (C < D → C-1), step 7 (C < D → no change, but this may indicate a special case or error).  

3. **Valve V2 (B-C):**  
   - **Uncertain Rule:**  
     - Step 3 (B == C → C-1, B unchanged).  
     - Steps 5-6 (B > C → no change).  
     - *Conflict:* Inconsistent behavior when B > C (no change vs. other steps).  
     *Unresolved:* Requires additional data to confirm the rule.  

**Applicability:**  
- **V1 and V3 rules** are consistent across observed steps.  
- **V2 rule** is **not fully determined** due to conflicting evidence.  

**Unresolved Cases:**  
- **V2's behavior** when B > C (steps 5-6 show no change, contradicting potential patterns).  
- **Step 3's C decrease** when B == C may be an anomaly or part of a larger rule.  

**Citations:**  
- Trajectory H15, steps 1, 2, 4, 7 for V1/V3; step 3 for V2.  

**Note:** This skill assumes that valve actions adjust connected tanks based on comparison, with the left tank modifying its level (±1) and the right tank unchanged. V2's rule remains untested and may require further validation.
