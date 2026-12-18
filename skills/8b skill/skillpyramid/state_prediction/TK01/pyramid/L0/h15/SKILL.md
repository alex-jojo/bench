---
name: state-prediction-tk01-h15
description: |
  Skill: Valve Delta Rules for Tank Level Adjustments
---

### Skill: Valve Delta Rules for Tank Level Adjustments

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison: HIGH (A > B)**  
     Apply delta: `[+1, 0, +1, 0]`  
     *Example:* When A=8, B=3 (HIGH), A and C increase by 1, others unchanged.

2. **Valve V2 (B-C):**
   - **Comparison: LOW (B < C)**  
     Apply delta: `[0, -1, +1, -1]`  
     *Example:* When B=3, C=10 (LOW), B decreases by 1, C increases by 1, D decreases by 1.

3. **Valve V3 (C-D):**
   - **Comparison: EQUAL (C = D)**  
     Apply delta: `[0, 0, 0, +1]`  
     *Example:* When C=8, D=8 (EQUAL), D increases by 1.
   - **Comparison: HIGH (C > D)**  
     Apply delta: `[+1, 0, +1, 0]`  
     *Example:* When C=12, D=6 (HIGH), A and C increase by 1, others unchanged.

**Unresolved Cases:**
- **V1:** No data for comparisons **LOW (A < B)** or **EQUAL (A = B)**.
- **V2:** No data for comparisons **HIGH (B > C)** or **EQUAL (B = C)**.
- **V3:** No data for comparison **LOW (C < D)**.

**Observations from Trajectory H15:**
- The rules are validated by steps where the specified valve and comparison match the recorded deltas. For example, V3's EQUAL case in step 1 and HIGH case in step 6 align with the derived deltas.
- Untested scenarios (e.g., V1 with LOW) may behave differently, but current evidence does not rule them out. 

**Applicability:**  
These rules are applicable for the given trajectory and derived from observed deltas. Future tasks must account for potential variations in untested cases.
