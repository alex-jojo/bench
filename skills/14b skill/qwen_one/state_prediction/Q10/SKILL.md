

### Skill for Instance Q10

**Key Rules:**
- **For each key press**, identify the two cards of the inspected color and their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
- **K1 (G):**
  - **BOTH_LEFT:** Swap the rightmost G in the left half (position 3) with position 5.
  - **BOTH_RIGHT:** Swap the leftmost G in the right half (position 4) with position 5.
  - **SPLIT:** Swap the left G (position 3) with position 2 and the right G (position 6) with position 5.
- **K2 (B):**
  - **BOTH_LEFT:** Swap the rightmost B in the left half (position 3) with position 5.
  - **BOTH_RIGHT:** Move the leftmost B in the right half (position 4) to position 1, shifting the rest right.
  - **SPLIT:** Swap the left B (position 3) with position 2 and the right B (position 6) with position 5.
- **K3 (R):**
  - **BOTH_LEFT:** Swap the rightmost R in the left half (position 3) with position 5.
  - **BOTH_RIGHT:** Move the leftmost R in the right half (position 4) to position 1, shifting the rest right.
  - **SPLIT:** Swap the left R (position 3) with position 2 and the right R (position 6) with position 5.

**Applicability:**
- These rules apply to all trajectories where the inspected color's cards are in the specified positions. For example:
  - **H01 (K2):** SPLIT case (B3 at position 3, B56 at 6) → swapped to positions 2 and 5.
  - **H03 (K2):** BOTH_LEFT (B99 at 1, B94 at 3) → swapped position 3 (B94) with 5.
  - **H02 (K2):** BOTH_RIGHT (B23 at 4, B59 at 5) → B23 moved to position 1, shifting others right.

**Unresolved Cases:**
- Some trajectories (e.g., H05, H16) show inconsistencies in K1/K3 behavior, suggesting potential exceptions or additional rules not captured by this model. Further analysis may refine these edge cases.