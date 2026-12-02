---
name: state-prediction-p03-h03
description: |
  Skill for Instance P03 with reuse of toggle-cell-value
---

### Skill for Instance P03

#### **Glyph Transition Rules**
Each glyph (g1, g2, g3) follows a consistent rule: **clicking a cell toggles its value (0 ↔ 1)**. This rule applies universally for all glyphs, regardless of their original state (0 or 1). The rule is applied simultaneously across the board using the state before the click, and neighboring cells are unaffected unless explicitly defined by the rule (which is not the case here).

---

### **Glyph-Specific Rules and Evidence**

#### **g1 (Buttons: B, H, I)**
- **Rule**: Clicking a g1 cell toggles its value.
- **Evidence**: 
  - **Step 1**: Clicking B (g1, value 0) toggled it to 1. No other cells changed.

#### **g2 (Buttons: A, C, F)**
- **Rule**: Clicking a g2 cell toggles its value.
- **Evidence**:
  - **Step 3**: Clicking F (g2, value 0) toggled it to 1.
  - **Step 8**: Clicking A (g2, value 1) toggled it to 0.
  - **No neighboring changes** observed.

#### **g3 (Buttons: D, E, G)**
- **Rule**: Clicking a g3 cell toggles its value.
- **Evidence**:
  - **Step 2**: Clicking D (g3, value 1) toggled it to 0.
  - **Step 4**: Clicking E (g3, value 1) toggled it to 0.
  - **Step 5**: Clicking D (g3, value 0) toggled it to 1.
  - **Step 6**: Clicking G (g3, value 0) toggled it to 1.
  - **No neighboring changes** observed.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check its current value** (0 or 1).
3. [reuse skill: toggle-cell-value | when: cell with any glyph (g1/g2/g3) is clicked | provides: value toggle without neighbor effects]
4. **Apply all changes simultaneously** using the original board state.

---

### **Unresolved Cases**
- **Neighboring cell interactions**: The trajectory provides no evidence of neighboring cells being affected by clicks.
- **Boundary conditions**: The rule assumes all cells are valid; no explicit handling of board edges is observed.

---

### **Summary**
The skill is based on the observed pattern that **clicking any cell toggles its value**, regardless of glyph. This rule is consistent across all glyphs and steps in the trajectory. Neighboring cells and boundary conditions remain untested.
