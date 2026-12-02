---
name: state-prediction-tk02-h18
description: |
  Skill: Valve Effect Rules Based on Comparison
---

### Skill: Valve Effect Rules Based on Comparison  
**Applicability:** This skill applies to instances where the valve assignments (V1: A-B, V2: B-C, V3: C-D) and comparison criteria (HIGH, EQUAL, LOW) are fixed. The changes to tank levels are determined by the comparison of the connected tanks and the valve's fixed behavior for each case.  

**Rules:**  
1. **Valve V1 (A-B):**  
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.  
   - **EQUAL (A = B):** A increases by 1, B remains unchanged.  
   - **LOW (A < B):** A increases by 1, B decreases by 1.  

2. **Valve V2 (B-C):**  
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.  
   - **EQUAL (B = C):** B increases by 1, C remains unchanged.  
   - **LOW (B < C):** B increases by 1, C decreases by 1.  

3. **Valve V3 (C-D):**  
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.  
   - **EQUAL (C = D):** C increases by 1, D remains unchanged.  
   - **LOW (C < D):** C increases by 1, D decreases by 1.  

**Observations from Trajectory H18:**  
- **Step 1 (V1, HIGH):** A=4→3 (−1), B=3→3 (0).  
- **Step 2 (V1, EQUAL):** A=3→4 (+1), B=3→3 (0).  
- **Step 3 (V3, LOW):** C=1→0 (−1), D=7→7 (0).  
- **Step 4 (V2, HIGH):** B=3→2 (−1), C=0→0 (0).  

**Unresolved Cases:**  
- **Inconsistencies in Tank Changes:** Steps 1 and 2 show changes in C and D, which are not part of the valve's connected tanks (V1). This may indicate data errors or unaccounted interactions.  
- **Valve V2's Effect on A:** Step 4 shows A=3→2 (−1) when V2 is opened, but V2 only connects B and C. This suggests either an untested interaction or a data inconsistency.  

**Conclusion:**  
The rules above are supported by steps where changes align with the connected tanks. However, untested cases (e.g., V2 affecting A) or data inconsistencies (e.g., non-connected tank changes) require further validation. The skill assumes valve effects are confined to connected tanks, with changes determined by the comparison.
