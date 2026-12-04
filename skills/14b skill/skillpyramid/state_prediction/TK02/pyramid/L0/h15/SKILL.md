---
name: state-prediction-tk02-h15
description: |
  Provisional Skill: Valve Action Effects from Trajectory H15
---

### Provisional Skill: Valve Action Effects from Trajectory H15

**Observed Rules:**

1. **V1 (A-B comparison):**
   - **EQUAL (A = B):**  
     Increases A by 1, decreases D by 1.  
     *Example:* Step 1: `[3,3,3,5]` → `[4,3,3,4]`.  
   - **HIGH (A > B):**  
     Decreases A by 1, decreases C by 1, increases D by 1.  
     *Example:* Step 2: `[4,3,3,4]` → `[3,3,2,5]`.  
   - **LOW (A < B):**  
     Increases A by 1, decreases D by 1 (same as EQUAL).  
     *Example:* Step 8: `[0,3,0,5]` → `[1,3,0,5]`.

2. **V2 (B-C comparison):**  
   - **HIGH (B > C):**  
     Decreases A by 1 (may be clamped to 0 if A = 0).  
     *Examples:* Steps 3, 5, and 6 (no visible change in step 6 due to clamping).

3. **V3 (C-D comparison):**  
   - **LOW (C < D):**  
     Decreases A by 1 and C by 1.  
     *Examples:* Steps 4 and 7: `[3,3,2,5]` → `[1,3,1,5]` and `[0,3,1,5]` → `[0,3,0,5]`.

**Untested Possibilities:**  
- V2's behavior for **EQUAL (B = C)** or **LOW (B < C)**.  
- V3's behavior for **EQUAL (C = D)** or **HIGH (C > D)**.

**Evidence:**  
- Trajectory H15 confirms the above rules for V1, V2 (HIGH), and V3 (LOW).  
- Cases involving untested comparisons (e.g., V2 EQUAL/LOW, V3 EQUAL/HIGH) remain **unruled out** but are **not validated** by this trajectory.  

**Note:** A single example cannot establish universal rules (e.g., V1's EQUAL and LOW cases share the same effect, but this may not hold generally).
