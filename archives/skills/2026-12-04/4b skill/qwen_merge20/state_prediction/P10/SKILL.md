

# Synthesized Skill for Instance P10

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Determine the column** of the cell (1, 2, or 3).
3. **Apply the rule based on glyph and column**:
   - **g1**:
     - Toggle the cell's value (0 ↔ 1).
     - **No adjacent cells are affected**.
   - **g2**:
     - If in **column 2**: Toggle the cell and the cell to the **right** (if within bounds).
     - If in **column 1 or 3**: Toggle only the cell.
   - **g3**:
     - If in **column 1**: Toggle only the cell.
     - If in **column 2 or 3**: Toggle the cell and the cell to the **left** (if within bounds).
4. **Apply changes simultaneously** using the **original board state** before the click.
5. **Clip at boundaries**: If a cell is at the edge of the board, ignore out-of-bounds neighbors.

---

## Conditional Rules

### **g1**
- **Rule**: Toggle the cell's value (0 ↔ 1).
- **Evidence**: Consistent in all sources (H01, H03, H04, H05, H06, H07, H10, H11, H15, H17, H19, H20).
- **Unresolved**: No evidence of adjacent-cell interactions.

### **g2**
- **Rule**:
  - **Column 2**: Toggle the cell and the cell to the **right** (if within bounds).
  - **Columns 1 or 3**: Toggle only the cell.
- **Evidence**: H02, H08, H13, H15, H17, H19.
- **Unresolved**: Uncertainty about behavior when the cell is 1 (no evidence in H19).

### **g3**
- **Rule**:
  - **Column 1**: Toggle only the cell.
  - **Columns 2 or 3**: Toggle the cell and the cell to the **left** (if within bounds).
- **Evidence**: H02, H08, H13, H15, H17, H19.
- **Unresolved**: No evidence for behavior when the cell is 1 (H19).

---

## Unresolved Cases

- **g2 on 1**: No evidence in the trajectory (H19).
- **g3 on 1**: No evidence in the trajectory (H19).
- **g2 in column 3**: No evidence in the trajectory (H02).
- **g3 in column 2**: Rule inferred from step 6 (H02), but not fully verified.

---

## Terminal Reward

- **Matching the goal** (e.g., "101010010") earns **1**.
- **Mismatch** earns **0**.
- **Unverified rules** may lead to incorrect predictions on new boards, but the skill is grounded in the observed trajectory.

---

## Notes

- **Boundary handling**: Clip at edges (e.g., no left/right neighbor for edge cells).
- **No chained clicks**: Changes are applied simultaneously using the original board state.
- **Unverified cases**: The rules for g2 and g3 when the cell is 1 are not confirmed by the provided trajectory.