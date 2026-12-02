---
name: state-prediction-tk10-h09
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the provided trajectory, the following rules govern the valve effects for each comparison case:

1. **V1 (A and B):**
   - **HIGH (A > B):** A increases by 1, B remains unchanged.
   - **EQUAL (A == B):** A and B remain unchanged.
   - **LOW (A < B):** A decreases by 1, B remains unchanged.

2. **V2 (B and C):**
   - **HIGH (B > C):** B increases by 2, C remains unchanged.
   - **EQUAL (B == C):** B increases by 3, C remains unchanged (observed in step H09 step 4).
   - **LOW (B < C):** B and C remain unchanged.

3. **V3 (C and D):**
   - **HIGH (C > D):** D increases by 1, C remains unchanged (untested case).
   - **EQUAL (C == D):** C and D remain unchanged (untested case).
   - **LOW (C < D):** D decreases by 1, C remains unchanged.

**Unresolved Cases:**
- **V3's EQUAL (C == D):** No observed data in the trajectory, so this case remains untested.
- **V2's EQUAL (B == C):** Validated in one instance (step H09 step 4), but other scenarios may differ.

**Supported Rules:**
- V1's effect is strictly tied to the comparison between A and B, with consistent +1/-1 changes for HIGH/LOW.
- V2's HIGH case (B > C) consistently adds +2 to B, while EQUAL adds +3 to B (unusual but observed).
- V3's LOW case (C < D) reliably reduces D by 1, but other cases lack data.

**Tested Possibility:**  
The trajectory confirms that V2's EQUAL case (B == C) results in B increasing by 3, which is consistent with the observed step (H09 step 4).  

**Untested Possibility:**  
V3's EQUAL (C == D) or V2's HIGH (B > C) in other scenarios may behave differently, but the given data only supports the observed behavior.  

This skill is derived from the trajectory H09, with all changes applied simultaneously and clamped to zero if negative.
