---
name: state-prediction-p08-h14
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with Core Toggle Operation
---

### Skill: Transition Rules for Glyphs g1, g2, g3 with Core Toggle Operation

#### **g1 (Buttons: B, E, I)**
- **Rule**: Clicking a g1 cell toggles itself (via core toggle operation) and, if the state was 0, toggles the cell directly below.
- **Evidence**:
  - **Step 1**: Clicking E (g1, state 1) → E toggles from 1 to 0 (no other changes).
  - **Step 6**: Clicking B (g1, state 0) → B toggles from 0 to 1, and E (directly below B) toggles from 0 to 1.

#### **g2 (Buttons: C, D, G)**
- **Rule**: Clicking a g2 cell toggles itself (via core toggle operation) and, if the state was 0, toggles the cell to the left.
- **Evidence**:
  - **Step 2**: Clicking G (g2, state 1) → G toggles from 1 to 0, and H (right of G) toggles from 1 to 0.
  - **Step 3**: Clicking C (g2, state 1) → C toggles from 1 to 0 (no other changes; possibly edge case).

#### **g3 (Buttons: A, F, H)**
- **Rule**: Clicking a g3 cell toggles itself (via core toggle operation) and, if the state was 0, toggles the cell to the right.
- **Evidence**:
  - **Step 4**: Clicking F (g3, state 0) → F toggles from 0 to 1 (no other changes; possibly edge case).
  - **Step 7**: Clicking A (g3, state 0) → A toggles from 0 to 1, and B (right of A) toggles from 1 to 0.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, g3).
2. **Check the current state** of the clicked cell (0 or 1).
3. [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle value]
4. **If the state was 0**:
   - **g1**: Toggle the cell directly below.
   - **g2**: Toggle the cell to the left.
   - **g3**: Toggle the cell to the right.
5. **Simultaneously apply changes** using the original board state before the click.
6. **Clip at board boundaries** (e.g., no cell to the left of A or right of I).

---

### **Unresolved Cases**
- **g2 and g3 edge cases**: Steps 3 (g2, state 1) and 4 (g3, state 0) show no adjacent changes, which may indicate boundary behavior or additional rules not fully observed.
- **g1 and g2 state 0 behavior**: Inconsistent results suggest possible dependencies on position or other factors not captured in the provided trajectory.
