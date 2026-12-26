

### Skill: Valve Operation Rules for Water Level Changes

**Rules for Valves V1, V2, V3 based on tank comparisons (HIGH, EQUAL, LOW):**

1. **V1 (A-B):**
   - **HIGH (A > B):** `[0, +1, 0, 0]`  
     *B increases by 1, A and C/D unchanged.*
   - **LOW (A < B):** `[0, -1, 0, +1]`  
     *B decreases by 1, D increases by 1.*
   - **EQUAL (A = B):** `[1, -1, -1, 0]`  
     *A increases by 1, B decreases by 1, C decreases by 1.*

2. **V2 (B-C):**
   - **HIGH (B > C):** `[-1, +1, -1, 0]`  
     *A decreases by 1, B increases by 1, C decreases by 1.*
   - **LOW (B < C):** `[0, -1, 0, 0]`  
     *B decreases by 1.*
   - **EQUAL (B = C):** `[-1, -1, 0, 0]`  
     *A and B decrease by 1.*

3. **V3 (C-D):**
   - **HIGH (C > D):** `[-1, 0, 0, -1]`  
     *A decreases by 1, D decreases by 1.*
   - **LOW (C < D):** `[-1, 0, -1, +1]`  
     *A decreases by 1, C decreases by 1, D increases by 1.*
   - **EQUAL (C = D):** `[1, 0, 0, 0]`  
     *A increases by 1.*

**Application Steps:**
- **Step 1:** Identify the opened valve (V1, V2, V3).
- **Step 2:** Compare the relevant tanks (e.g., A vs. B for V1) to determine the comparison case (HIGH, EQUAL, LOW).
- **Step 3:** Apply the corresponding delta vector to all four tanks, clamping negative values to 0.
- **Step 4:** Verify consistency with observed trajectories (e.g., H01, H02, H03, H08, H12, H16).

**Unresolved Cases:**  
No contradictions found in the provided trajectories. All cases align with the derived rules. For example, H12’s V1 EQUAL case and H08’s V3 HIGH case confirm the rules. Future tasks should follow these deltas for accurate predictions.