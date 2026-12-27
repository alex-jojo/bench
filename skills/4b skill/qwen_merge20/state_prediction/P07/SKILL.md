

# Skill: Button Click Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` **flips its value** (0 ↔ 1). **No neighbors are affected**.
- **Evidence**: All observed steps (e.g., clicking `G`, `I`, `C`) confirm that the clicked cell flips, with no changes to neighbors.
- **Applicability**: Always flips the clicked cell, regardless of its original state (0 or 1).

### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` **flips its value** (0 ↔ 1). **No neighbors are affected**.
- **Evidence**: Steps involving `H`, `F`, and `A` show that the clicked cell flips, with no neighbor changes.
- **Applicability**: Always flips the clicked cell, regardless of its original state (0 or 1).

### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` **flips its value** (0 ↔ 1). **If the cell is 1**, the **left neighbor** is flipped **only if it was 0**.
- **Evidence**: 
  - Clicking `B` (g3, 1) flips `B` to 0 and `A` (0) to 1.
  - Clicking `E` (g3, 1) flips `E` to 0 and `D` (0) to 1.
  - Clicking `D` (g3, 1) flips `D` to 0, but `C` (0) remains 0 (contradicts the rule, suggesting boundary or neighbor state exceptions).
- **Unresolved Cases**: The rule may not apply consistently for edge cases (e.g., `D` has no left neighbor) or when the left neighbor is 1.

---

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's original value** (0 or 1) before the click.
3. **Apply the rule**:
   - **g1/g2**: Flip the clicked cell (0 ↔ 1). **No neighbors are modified**.
   - **g3**: 
     - Flip the clicked cell (0 ↔ 1).
     - If the cell is **1**, and the left neighbor is **0**, flip the left neighbor to **1**.
     - If the left neighbor is **1**, leave it unchanged.
4. **Apply all changes simultaneously** using the original board state (before the click).
5. **Clip at boundaries**: If the cell is on the edge, ignore out-of-bounds neighbors.

---

## Unresolved Cases

- **g3**: 
  - The rule for flipping the left neighbor when the cell is 1 and the neighbor is 0 is supported by some evidence (e.g., `B`, `E`) but contradicted in others (e.g., `D`). This may indicate boundary conditions or exceptions not covered in the trajectory.
  - No evidence confirms the rule for g3 when the cell is 0 or when the left neighbor is 1.

- **g2/g3**: 
  - Some sources suggest that g2/g3 may affect neighbors under specific conditions (e.g., g2 flips right neighbor if cell is 1), but these are not confirmed by the provided trajectory.

---

## Terminal Reward

- A terminal reward of **1** is given if the final board matches the goal state (`001111001`). The rules apply independently of the goal, and the reward is determined solely by the final board state.

---

## Notes

- This skill synthesizes rules from multiple sources, prioritizing consistent evidence. Conflicting rules (e.g., g3 neighbor effects) are noted as unresolved cases.
- The rules for g1 and g2 are well-supported by the trajectory, while g3's behavior remains partially unverified due to inconsistent evidence.