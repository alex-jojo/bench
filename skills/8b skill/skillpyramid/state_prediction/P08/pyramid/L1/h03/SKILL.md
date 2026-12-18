---
name: state-prediction-p08-h03
description: |
  Skill for P08 with reuse of toggle-cell-value
---

### Skill for P08

#### **Glyph Rules**

**g1**  
- **Rule**: Clicking a `g1` cell toggles its value.  
- **Evidence**:  
  - Step 4: Clicking `I` (g1, 0) → `I` becomes 1.  
  - Step 7: Clicking `I` (g1, 1) → `I` becomes 0.  
  - **Application**: Always toggle the clicked `g1` cell.  

**g2**  
- **Rule**: Clicking a `g2` cell toggles its value.  
- **Evidence**:  
  - Step 2: Clicking `G` (g2, 1) → `G` becomes 0.  
  - Step 5: Clicking `C` (g2, 0) → `C` becomes 1.  
  - Step 6: Clicking `D` (g2, 0) → `D` becomes 1.  
  - **Application**: Always toggle the clicked `g2` cell.  

**g3**  
- **Rule**: Clicking a `g3` cell toggles its value.  
- **Evidence**:  
  - Step 1: Clicking `F` (g3, 1) → `F` becomes 0.  
  - Step 3: Clicking `A` (g3, 1) → `A` becomes 0.  
  - **Application**: Always toggle the clicked `g3` cell.  

---

#### **Unresolved Cases**  
- **Neighbor Effects**: The rules do not involve neighbor interactions in the observed trajectory. While the problem states that same-glyph clicks may affect neighbors differently based on the clicked cell's value, no such effects are visible in the provided data.  
- **Boundary Behavior**: No steps involve edge cells with neighbors outside the board, so boundary rules cannot be inferred.  

---

#### **Application Procedure**  
1. **Identify the Glyph**: Determine the glyph of the clicked button (e.g., `A` is `g3`, `B` is `g1`, etc.).  
2. [reuse skill: toggle-cell-value | when: clicking a cell | provides: toggling value]  
3. **No Neighbor Changes**: The rules do not affect neighboring cells in the observed cases.  

---

#### **Conclusion**  
The recorded trajectory demonstrates that clicking any cell toggles its value regardless of its glyph. While the problem hints at neighbor-dependent rules, the evidence does not support such interactions. This skill delegates the core toggle operation to the reusable `toggle-cell-value` skill.
