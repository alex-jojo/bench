

# Synthesized Skill for Instance P11

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell’s value (0 or 1)** before the click.
3. **Apply the glyph-specific rule** based on the value:
   - **g1**: Toggle self and the cell to the right (if in bounds) **if the cell is 0**. Toggle self **if the cell is 1**.
   - **g2**: Toggle self **regardless of its value** (0 or 1).
   - **g3**: Toggle self and the cell to the right (if in bounds) **if the cell is 1**. Toggle self **if the cell is 0**.
4. **Clip at board boundaries** (e.g., ignore out-of-bounds cells).
5. **Apply changes simultaneously** using the original board state before the click.
6. **Do not trigger chained clicks** (e.g., no further actions based on the result of this click).

---

## Conditional Rules

### **Glyph g1**
- **If the cell is 0**: Toggle the clicked cell and the cell directly to its **right** (if within bounds).
  - Example: Clicking **F** (row 2, column 3) toggles **F** and **I** (row 3, column 3).
- **If the cell is 1**: Toggle only the clicked cell.
- **Uncertainty**: 
  - Some sources mention toggling the **cell below** when 0 (H07, H13, H20), while others mention the **right** (H04, H12, H16). This discrepancy remains unresolved.
  - No evidence for g1 when the cell is 1 and the right neighbor exists.

---

### **Glyph g2**
- **Always toggle the clicked cell** (0 ↔ 1) **regardless of its value**.
- **Uncertainty**:
  - Some sources suggest **setting to 1** when 0 (H01, H04, H20), but others show **toggle** behavior (H06, H02, H03, H09). This conflict is unresolved.
  - No evidence for neighbor effects when clicking g2.

---

### **Glyph g3**
- **If the cell is 1**: Toggle the clicked cell and the cell directly to its **right** (if within bounds).
  - Example: Clicking **H** (row 3, column 2) toggles **H** and **I** (row 3, column 3).
- **If the cell is 0**: Toggle only the clicked cell.
- **Uncertainty**:
  - Some sources suggest toggling the **cell below** when 1 (H19), while others mention the **right** (H12, H13, H20). This discrepancy remains unresolved.
  - No evidence for g3 when the cell is 0 and the right neighbor exists.

---

## Unresolved Cases
- **g1**: Inconsistent neighbor behavior when 0 (right vs. below). No data for g1 when 1 and right neighbor exists.
- **g2**: Conflict between "set to 1 on 0" (H01, H04, H20) and "toggle self" (H02, H06, etc.). No neighbor effects tested.
- **g3**: Inconsistent neighbor behavior when 1 (right vs. below). No data for g3 when 0 and right neighbor exists.

---

## Summary
- **g1**: Toggle self and right neighbor (if in bounds) when 0; toggle self when 1.
- **g2**: Toggle self regardless of value.
- **g3**: Toggle self and right neighbor (if in bounds) when 1; toggle self when 0.
- **All changes apply simultaneously** using the original board state.
- **Boundary clipping**: Ignore out-of-bounds cells.
- **No chained clicks**: Changes are applied in isolation.