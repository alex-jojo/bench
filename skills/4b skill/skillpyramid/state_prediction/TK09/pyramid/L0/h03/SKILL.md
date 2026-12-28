---
name: state-prediction-tk09-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H03, the following rules are supported:  
- **V3 (C and D):** When **C < D** (LOW), the delta is `[0, 0, 0, +1]`.  
- **V2 (B and C):** When **B > C** (HIGH), the delta is `[0, +1, -1, 0]`.  

**Unresolved Cases:**  
- **V2** when **B < C** (LOW) or **B = C** (EQUAL) are untested.  
- **V1 (A and B)** has no observed usage in this trajectory.  

**Evidence:**  
- Steps 1, 2, 5, 6, and 7 confirm V3's LOW case.  
- Steps 3, 4, and 5 confirm V2's HIGH case.  

**Note:** A single example cannot establish universal rules, so other scenarios remain unverified.
