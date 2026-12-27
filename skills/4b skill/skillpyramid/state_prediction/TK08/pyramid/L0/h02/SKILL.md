---
name: state-prediction-tk08-h02
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory, the following rules are supported for valve operations:

1. **V1 (A & B):**  
   - **Comparison: HIGH (B > A)** → Delta: `[0, -1, 0, 0]`  
     (e.g., when B > A, B decreases by 1, others unchanged.)

2. **V2 (B & C):**  
   - **Comparison: EQUAL (B = C)** → Delta: `[-1, -1, 0, 0]`  
     (e.g., when B = C, both B and A decrease by 1, C and D unchanged.)  
   - **Comparison: HIGH (C > B)** → Delta: `[0, 0, 0, 0]`  
     (e.g., when C > B, no changes occur.)

3. **V3 (C & D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, 0, -1]`  
     (e.g., when C > D, D decreases by 1, others unchanged.)

**Unresolved Cases:**  
- **V2 (B & C):** If B < C (LOW), no data exists to infer rules.  
- **V1 (A & B):** If B = A (EQUAL) or B < A (LOW), no data exists.  
- **V3 (C & D):** If C = D (EQUAL) or C < D (LOW), no data exists.  

**Evidence:**  
- Trajectory ID "H02" confirms the rules for V1 (HIGH), V2 (EQUAL, HIGH), and V3 (HIGH).  
- All changes are applied simultaneously, with tank levels clamped to zero if negative.  

**Conclusion:**  
The rules are validated for specific comparison cases in the trajectory, but other cases remain untested and require further data.
