

```markdown
# Skill: Predict Water Levels After Valve Opening

## Application Procedure

1. **Identify the Valve:**
   - **V1** affects tanks **A** and **B**.
   - **V2** affects tanks **B** and **C**.
   - **V3** affects tanks **C** and **D**.

2. **Determine the Comparison Case:**
   - Compare the two tanks assigned to the valve:
     - **HIGH** if the left tank (first in the pair) has a higher value than the right.
     - **EQUAL** if they are equal.
     - **LOW** if the left tank has a lower value than the right.

3. **Apply the Delta Vector Based on Valve and Comparison:**
   - **V1 (A & B):**
     - **EQUAL**: Delta = `[0, 0, -1, 0]` (supported by H01, H07, H11, H06, H16, H17, H18, H19)
     - **LOW**: Delta = `[0, -1, 0, 0]` (supported by H01, H04, H07, H09, H11, H14, H15, H16, H17, H18, H19)
     - **HIGH**: Delta = `[0, -1, +1, +1]` (supported by H05, H10, H13, H18)
     - **Conflict**: V1's HIGH case may have conflicting deltas (H02 vs H05), but H05's example is clear.

   - **V2 (B & C):**
     - **EQUAL**: Delta = `[-1, 0, +1, 0]` (supported by H01, H06, H07, H11, H12, H13, H16, H17, H18, H19)
     - **LOW**: Delta = `[0, 0, 0, +1]` (supported by H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19)
     - **HIGH**: Delta = `[0, +1, -1, 0]` (supported by H03, H04, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19)
     - **Conflict**: V2's LOW case in H20 shows a conflicting delta `[0, 0, 0, 0]`, but majority support `[0, 0, 0, +1]`.

   - **V3 (C & D):**
     - **LOW**: Delta = `[-1, 0, 0, +1]` (supported by H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19)
     - **EQUAL**: Delta = `[0, 0, +1, 0]` (supported by H01, H07, H11, H12, H13, H16, H17, H18, H19)
     - **HIGH**: Delta = `[0, 0, +1, 0]` (supported by H02, H06, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19)
     - **Conflict**: V3's EQUAL case in H02 is `[-1, -1, +1, 0]`, but majority support `[0, 0, +1, 0]`.

4. **Apply the Delta Vector to All Tanks:**
   - For each tank (A, B, C, D), compute the new value as `max(0, before[i] + delta[i])`.

## Conditional Rules

- **V1 (A & B):**
  - **EQUAL**: Apply `[0, 0, -1, 0]` to all tanks.
  - **LOW**: Apply `[0, -1, 0, 0]` to all tanks.
  - **HIGH**: Apply `[0, -1, +1, +1]` to all tanks.

- **V2 (B & C):**
  - **EQUAL**: Apply `[-1, 0, +1, 0]` to all tanks.
  - **LOW**: Apply `[0, 0, 0, +1]` to all tanks.
  - **HIGH**: Apply `[0, +1, -1, 0]` to all tanks.

- **V3 (C & D):**
  - **LOW**: Apply `[-1, 0, 0, +1]` to all tanks.
  - **EQUAL**: Apply `[0, 0, +1, 0]` to all tanks.
  - **HIGH**: Apply `[0, 0, +1, 0]` to all tanks.

## Unresolved Cases

- **V1's HIGH case**: Conflicting deltas between H02 and H05. Use the delta from H05's example `[0, -1, +1, +1]`.
- **V2's LOW case**: Conflicting delta in H20. Use the majority-supported delta `[0, 0, 0, +1]`.
- **V3's EQUAL case**: Conflicting deltas between H02 and H07. Use the delta from H07's example `[0, 0, +1, 0]`.

## Notes

- The delta vector applies to all four tanks simultaneously.
- If a resulting level is below zero, set it to zero.
- The rules are based on the provided trajectory and supported by multiple sources, with conflicts noted and resolved based on majority support or clear examples.
```