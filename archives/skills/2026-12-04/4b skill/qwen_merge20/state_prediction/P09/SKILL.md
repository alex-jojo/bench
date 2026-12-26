

```markdown
# State-Transition Rules for Glyphs g1, g2, and g3 (Instance P09)

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's state** (0 or 1) **before the click**.
3. **Apply the corresponding rule** based on the glyph and the cell's state.
4. **Apply all changes simultaneously** using the original board state.
5. **Clip at boundaries** (e.g., ignore out-of-bounds neighbors).

---

## Glyph g1 Transition Rules
- **If the cell is 0**:  
  - Toggle the cell itself.  
  - If the cell is **not on the edge**, toggle the cell **to the right** (if within bounds).  
  - **Edge Case**: If the cell is in the last column (e.g., I), only toggle the cell itself.  
- **If the cell is 1**:  
  - Toggle the cell itself.  
  - If the cell is **not on the edge**, toggle the cell **below** (if within bounds).  
  - **Edge Case**: If the cell is in the last row (e.g., I), only toggle the cell itself.  

**Unresolved Cases**:  
- Behavior for cells in the last column or row may vary.  
- No evidence of toggling diagonal cells (e.g., clicking E toggles H).

---

## Glyph g2 Transition Rules
- **If the cell is 0**:  
  - Toggle the cell itself.  
  - Toggle the cell **to the left** (if within bounds).  
  - **Edge Case**: If the cell is in the first column (e.g., A), only toggle the cell itself.  
- **If the cell is 1**:  
  - Toggle the cell itself.  
  - Toggle the cell **to the left** (if within bounds).  
  - **Edge Case**: If the cell is in the first column (e.g., A), only toggle the cell itself.  

**Unresolved Cases**:  
- No evidence of toggling cells above or below.  
- Behavior for edge cells may vary.

---

## Glyph g3 Transition Rules
- **If the cell is 0**:  
  - Toggle the cell itself.  
- **If the cell is 1**:  
  - Toggle the cell itself.  
  - **No evidence of neighbor interactions** in the trajectory.  

**Unresolved Cases**:  
- No observed effects on neighboring cells.  
- Rule may vary for edge cells (e.g., G, H).

---

## Notes on Uncertainty
- **g1**: Rules depend on the cell's state and position. Corner cells (e.g., I) only toggle themselves.
- **g2**: Rules apply to all cells, but edge cases (e.g., A) may limit neighbor interactions.
- **g3**: No neighbor interactions observed; rule is consistent with toggling itself.

---

## Terminal Reward
- **1** if the final board matches the goal state.  
- **0** otherwise.  

This skill synthesizes observed patterns from the trajectory, with unresolved cases noted for untested scenarios. Rules apply independently of the goal or remaining clicks.
```