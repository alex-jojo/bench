---
name: state-prediction-tk01-h07
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory H07, the following rules are supported:  

1. **V1 (A/B):**  
   - **EQUAL (A = B):** Delta [0, +1, 0, 0] (B increases by 1).  
   - **LOW (A < B):** Delta [-1, +1, 0, 0] (A decreases by 1, B increases by 1).  
   - **HIGH (A > B):** Untested.  

2. **V2 (B/C):**  
   - **EQUAL (B = C):** Delta [0, 0, +1, 0] (C increases by 1).  
   - **LOW (B < C):** Delta [0, +1, +1, 0] (B and C both increase by 1).  
   - **HIGH (B > C):** Untested.  

3. **V3 (C/D):**  
   - **HIGH (C > D):** Delta [0, 0, 0, 0] (no change).  
   - **EQUAL (C = D) or LOW (C < D):** Untested.  

**Unresolved Cases:**  
- V1 HIGH, V2 HIGH, V3 EQUAL/LOW remain unverified.  
- No evidence confirms or rules out these scenarios.  

**Evidence:**  
- Trajectory H07 confirms V1/EQUAL, V1/LOW, V2/EQUAL, V2/LOW, and V3/HIGH.  
- All changes apply simultaneously, with zero-padding for negative values.  

**Note:** The skill assumes fixed delta vectors for all comparison cases, but untested cases may vary.
