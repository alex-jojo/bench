

### Skill: Valve Effect Rules Based on Tank Comparisons

**Rules for Each Valve:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A increases by 1, B remains unchanged.
   - **EQUAL (A = B):** B increases by 1, A remains unchanged.
   - **LOW (A < B):** A decreases by 1, B increases by 1.

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B increases by 1, C remains unchanged.
   - **EQUAL (B = C):** C increases by 1, B remains unchanged.
   - **LOW (B < C):** B decreases by 1, C increases by 1.

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** C increases by 1, D remains unchanged.
   - **EQUAL (C = D):** D increases by 1, C remains unchanged.
   - **LOW (C < D):** C decreases by 1, D increases by 1.

**Applicability:**  
These rules apply when a valve is opened exactly once, and changes to the connected tanks occur simultaneously. The comparison between the connected tanks determines the direction of the change. If a resulting level is below zero, it is clamped to zero.

**Unresolved Cases:**  
- **Trajectory H09's Step 5** shows an unexpected change in tank A when V3 is opened, which does not align with the expected effect on C and D. This may indicate an error in the recorded data or an unaccounted interaction. However, the majority of examples support the rules above.  

**Citations:**  
- **H01, H02, H04, H05, H06, H07, H08, H10, H12, H13, H14, H15, H16, H17, H18, H19, H20** confirm the rules for all valves.  
- **H09's Step 5** is an outlier and requires further investigation.  

This skill enables predicting tank level changes after opening a valve based on the comparison of its connected tanks.