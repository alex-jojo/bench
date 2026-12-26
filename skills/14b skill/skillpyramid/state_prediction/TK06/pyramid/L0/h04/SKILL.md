---
name: state-prediction-tk06-h04
description: |
  Skill: Valve Action Effects from Trajectory H04
---

### Skill: Valve Action Effects from Trajectory H04

**Supported Rules:**
1. **V3 (C vs D) - LOW (C < D):**  
   - **Delta:** `[0, +1, 0, -1]`  
   - **Evidence:** Observed in steps 1 and 2 of H04. When C < D, opening V3 increases B by 1 and decreases D by 1.  
   - **Applicability:** Confirmed for this case.  

2. **V2 (B vs C) - HIGH (B > C):**  
   - **Delta:** `[0, 0, +1, -1]`  
   - **Evidence:** Observed in steps 3–7 of H04. When B > C, opening V2 increases C by 1 and decreases D by 1.  
   - **Applicability:** Confirmed for this case.  

3. **V2 (B vs C) - EQUAL (B = C):**  
   - **Delta:** `[+1, 0, 0, 0]`  
   - **Evidence:** Observed in step 8 of H04. When B = C, opening V2 increases A by 1.  
   - **Applicability:** Confirmed for this case, but only one example exists.  

**Unresolved Cases:**
- **V2 (B vs C) - LOW (B < C):** No data in H04.  
- **V3 (C vs D) - HIGH (C > D) or EQUAL (C = D):** No data in H04.  
- **V1 (A vs B):** Not used in H04.  

**Conclusion:**  
The trajectory supports specific valve rules for V2 and V3 in observed comparison cases. However, other cases (e.g., V2 LOW, V3 HIGH/EQUAL) remain untested. The EQUAL case for V2 is provisionally supported but requires further validation.  

**Trajectory ID:** H04  
**Observations:** Confirmed deltas for V3 LOW and V2 HIGH/EQUAL. Unresolved cases for V2 LOW and V3 HIGH/EQUAL.
