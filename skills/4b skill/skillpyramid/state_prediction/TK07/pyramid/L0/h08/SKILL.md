---
name: state-prediction-tk07-h08
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory H08 establishes the following rules for valve actions:  

1. **V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[0, -1, 0, 0]`.  
     *Example:* When A=8, B=10 (LOW), V1 reduces B by 1 (from 10 → 9).  

2. **V2 (B/C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, 0, -1, 0]`.  
     *Example:* When B=10, C=3 (HIGH), V2 reduces C by 1 (from 3 → 2).  

3. **V3 (C/D):**  
   - **Comparison: EQUAL (C = D)** → Delta: `[0, 0, +1, 0]`.  
     *Example:* When C=3, D=3 (EQUAL), V3 increases C by 1 (from 3 → 4).  

**Unresolved Cases:**  
- **V1:** Rules for **EQUAL (A = B)** or **HIGH (A > B)** are untested.  
- **V2:** Rules for **EQUAL (B = C)** or **LOW (B < C)** are untested.  
- **V3:** Rules for **HIGH (C > D)** or **LOW (C < D)** are untested.  

**Evidence:**  
- Step 1 (V3, EQUAL): C increases by 1.  
- Step 2 (V1, LOW): B decreases by 1.  
- Step 3 (V2, HIGH): C decreases by 1.  
- Step 6 (V2, HIGH): C=0 → delta -1 clamped to 0.  

**Note:** The trajectory confirms these rules but does not cover all possible comparisons. Untested cases may have different behavior.
