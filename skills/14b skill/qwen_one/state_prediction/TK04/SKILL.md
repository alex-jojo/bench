

### Skill: Valve Action Rules for Water Level Adjustments

**Supported Rules:**

1. **V1 (A-B)**
   - **HIGH (A > B):** `[+1, 0, -1, +1]`  
     *Example:* H03 step 1: A increases, B stays, C decreases, D increases.
   - **EQUAL (A = B):** `[-1, 0, +1, 0]`  
     *Example:* H05 step 3: A decreases, C increases.
   - **LOW (A < B):** `[0, +1, 0, 0]`  
     *Example:* H02 step 1: B increases.

2. **V2 (B-C)**
   - **HIGH (B > C):** `[+1, -1, +1, 0]`  
     *Example:* H01 step 2, H02 step 2: A increases, B decreases, C increases.
   - **EQUAL (B = C):** Unresolved (no clear pattern in data).
   - **LOW (B < C):** `[0, 0, 0, +1]`  
     *Example:* H01 step 3, H05 step 4: D increases.

3. **V3 (C-D)**
   - **EQUAL (C = D):** `[0, 0, 0, +1]`  
     *Example:* H01 step 1, H05 step 1: D increases.
   - **HIGH (C > D):** Unresolved (no clear pattern in data).
   - **LOW (C < D):** Unresolved (no clear pattern in data).

**Unresolved Cases:**  
- V2 EQUAL, V2 HIGH, V3 HIGH, V3 LOW.  
  *No consistent patterns observed in trajectories for these cases.*

**Citations:**  
- H01, H02, H03, H05 for V1/V2/V3 patterns.  
- H07, H08 for V2 HIGH consistency.  
- H01 step 3, H05 step 4 for V2 LOW.  

**Note:** Rules for unresolved cases require further data or explicit constraints. Apply confirmed rules cautiously and validate against new observations.