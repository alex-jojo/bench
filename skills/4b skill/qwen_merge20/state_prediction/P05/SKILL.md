

# Synthesized Skill for Instance P05

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's state** (0 or 1) before the click.
3. **Apply the corresponding rule** based on the glyph and the cell's state:
   - **g1**:
     - If the cell is **0**: Toggle the cell and its **left and right neighbors** (if within bounds).
     - If the cell is **1**: Toggle the cell and its **up and down neighbors** (if within bounds).
   - **g2**:
     - If the cell is **0**: Toggle the cell and its **up and down neighbors** (if within bounds).
     - If the cell is **1**: Toggle the cell and its **left and right neighbors** (if within bounds).
   - **g3**:
     - If the cell is **0**: Toggle the cell and its **all neighbors** (up, down, left, right) if within bounds.
     - If the cell is **1**: Toggle the cell and its **all neighbors** (up, down, left, right) if within bounds.
4. **Clip at boundaries**: If the cell is on the edge or corner, only affect valid neighbors.
5. **Apply changes simultaneously** using the original board state before the click.

---

## Conditional Rules

### **g1**
- **When clicked and the cell is 0**:
  - Toggle the cell itself.
  - Toggle the cell to the **left** (if within bounds).
  - Toggle the cell to the **right** (if within bounds).
- **When clicked and the cell is 1**:
  - Toggle the cell itself.
  - Toggle the cell **above** (if within bounds).
  - Toggle the cell **below** (if within bounds).

### **g2**
- **When clicked and the cell is 0**:
  - Toggle the cell itself.
  - Toggle the cell **above** (if within bounds).
  - Toggle the cell **below** (if within bounds).
- **When clicked and the cell is 1**:
  - Toggle the cell itself.
  - Toggle the cell to the **left** (if within bounds).
  - Toggle the cell to the **right** (if within bounds).

### **g3**
- **When clicked and the cell is 0 or 1**:
  - Toggle the cell itself.
  - Toggle the cell **above** (if within bounds).
  - Toggle the cell **below** (if within bounds).
  - Toggle the cell to the **left** (if within bounds).
  - Toggle the cell to the **right** (if within bounds).

---

## Unresolved Cases

1. **g3**:
   - The rule for g3 is not fully confirmed. In some sources, it toggles only the right neighbor, while others suggest toggling all neighbors. This discrepancy remains unresolved.
   - No evidence exists for g3 behavior when the cell is 0, though the rule assumes it toggles all neighbors regardless of the cell's state.

2. **Boundary Effects**:
   - For edge cells, the rules may not apply to all neighbors (e.g., no left neighbor for the leftmost column, no right neighbor for the rightmost column).
   - The exact behavior for g1 and g2 at the edges is not fully defined but follows the "clip at boundaries" rule.

3. **g1/g2 Conflicts**:
   - Some sources suggest that g1 and g2 toggle only the cell itself, while others indicate they affect neighbors based on the cell's state. These conflicting rules are not fully resolved.

---

## Notes

- **Terminal Reward**: The skill does not directly affect the terminal reward, which is determined by the final state matching the goal.
- **Simultaneous Updates**: All changes are applied using the original board state before the click to ensure no chained effects.
- **Boundary Handling**: Cells on the edge or corner only affect valid neighbors (e.g., no "right" neighbor for the rightmost cell).

This skill synthesizes the most supported rules from the sources, while noting unresolved cases and potential conflicts. The rules are based on the observed trajectory and apply to any board configuration.