

### Skill: Toggle Button States by Glyph

#### **Overview**
Clicking a button with glyph `g1`, `g2`, or `g3` toggles its own state (0 ↔ 1). No neighboring cells are affected by the click, and the transition rule applies independently of the button's initial state (0 or 1). This rule holds for all glyphs and all board configurations observed in the trajectories.

---

### **Glyph-Specific Rules**

#### **g1**
- **Transition Rule**: Clicking a `g1` button toggles its own state (0 → 1 or 1 → 0).
- **Evidence**: 
  - Trajectory **H02** (clicking `H` [g1] when it was 1 → 0, then clicking `B` [g1] when it was 0 → 1).
  - Trajectory **H03** (clicking `H` [g1] when it was 0 → 1).
- **Application**: Clicking `g1` toggles its own state.

#### **g2**
- **Transition Rule**: Clicking a `g2` button toggles its own state (0 → 1 or 1 → 0).
- **Evidence**: 
  - Trajectory **H02** (clicking `E` [g2] when it was 1 → 0).
  - Trajectory **H03** (clicking `G` [g2] when it was 0 → 1, then clicking `G` again when it was 1 → 0).
  - Trajectory **H06** (clicking `E` [g2] when it was 1 → 0).
- **Application**: Clicking `g2` toggles its own state.

#### **g3**
- **Transition Rule**: Clicking a `g3` button toggles its own state (0 → 1 or 1 → 0).
- **Evidence**: 
  - Trajectory **H01** (clicking `I` [g3] when it was 1 → 0).
  - Trajectory **H03** (clicking `I` [g3] when it was 0 → 1).
  - Trajectory **H04** (clicking `A` [g3] when it was 1 → 0).
- **Application**: Clicking `g3` toggles its own state.

---

### **Application Procedure**
1. **Identify the glyph** of the button to be clicked (g1, g2, or g3).
2. **Click the button**. 
3. **The button's state** toggles (0 → 1 or 1 → 0).
4. **No neighboring cells** are affected by the click.

---

### **Unresolved Cases**
- The problem statement mentions that clicking a 0 or 1 for the same glyph may affect neighboring cells differently, but **no such cases** are observed in the provided trajectories. All transitions involve only the clicked cell's state changing. This suggests the rule may be general (toggling only the clicked cell) or that the observed data does not include such edge cases. 

---

### **Supporting Evidence**
- All trajectories show that clicking a button toggles its own state, with no changes to neighboring cells.
- The rule holds consistently across all glyphs and board states in the provided examples.