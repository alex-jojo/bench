

### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**

For each valve, the change vector depends on the comparison between the assigned tanks before opening the valve:

1. **V1 (A-B):**
   - **HIGH (A > B):** `[1, 0, 1, 0]` → A+1, B+0, C+1, D+0.
   - **EQUAL (A = B):** `[0, 1, 0, 0]` → A+0, B+1, C+0, D+0.
   - **LOW (A < B):** `[-1, 1, 0, 0]` → A-1, B+1, C+0, D+0.

2. **V2 (B-C):**
   - **HIGH (B > C):** `[0, 1, 0, 1]` → A+0, B+1, C+0, D+1.
   - **EQUAL (B = C):** `[0, 0, 1, 0]` → A+0, B+0, C+1, D+0.
   - **LOW (B < C):** `[0, -1, 1, -1]` → A+0, B-1, C+1, D-1.

3. **V3 (C-D):**
   - **HIGH (C > D):** `[1, 0, 1, 0]` → A+1, B+0, C+1, D+0.
   - **EQUAL (C = D):** `[0, 0, 0, 1]` → A+0, B+0, C+0, D+1.
   - **LOW (C < D):** `[-1, 0, -1, 1]` → A-1, B+0, C-1, D+1.

**Applicability:**
- **Comparison Logic:** For each valve, compare the left tank (A for V1, B for V2, C for V3) with the right tank (B for V1, C for V2, D for V3). Use HIGH, EQUAL, or LOW based on the result.
- **Delta Application:** Apply the corresponding delta vector to all four tanks simultaneously. Clamp negative values to 0.

**Unresolved Cases:**
- All observed trajectories align with the above rules. No conflicting deltas were found across the provided data.

**Citations:**
- Trajectories H01–H20 confirm consistent application of these rules for all valve-comparison cases.