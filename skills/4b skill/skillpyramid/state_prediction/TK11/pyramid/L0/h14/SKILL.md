---
name: state-prediction-tk11-h14
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on trajectory **H14**, the following rules are supported:  

1. **Valve V1 (A/B):**  
   - **Comparison HIGH (A > B):** Delta vector `[0, +1, 0, 0]`.  
     - Observed in steps 3, 4, 5 (e.g., B increases by 1 when A > B).  

2. **Valve V2 (B/C):**  
   - **Comparison EQUAL (B = C):** Delta vector `[0, -1, 0, +1]`.  
     - Observed in steps 1, 2 (e.g., B decreases by 1, D increases by 1).  
   - **Comparison HIGH (B > C):** Delta vector `[0, 0, 0, -1]`.  
     - Observed in step 6 (e.g., D decreases by 1 when B > C).  

**Unresolved Cases:**  
- **Valve V3 (C/D):** No observations in trajectory H14.  
- **Valve V1 Comparison LOW (A < B):** No data to infer rules.  
- **Valve V2 Comparison LOW (B < C):** No data to infer rules.  

**Notes:**  
- All deltas are applied simultaneously, with tank levels clamped to zero if negative.  
- The trajectory’s reward of 0 indicates the goal `[7,5,4,8]` was not reached, but individual steps adhere to the derived rules.  
- No general rules (e.g., "always +1 for V3") can be confirmed due to insufficient data.  

**Trajectory ID:** H14  
**Observations:** Steps 1–6 validate the rules for V1 and V2 under specific comparison cases.
