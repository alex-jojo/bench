---
name: state-prediction-p05-h09
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles **itself** and the **cell directly below** (if within bounds).  
**Evidence**:  
- **Trajectory H09, Step 2**: Clicking **H (g1)** (value `1`) toggled **H** from `1` → `0`. No cell below, so only H changed.  
- **Trajectory H09, Step 4**: Clicking **B (g1)** (value `1`) toggled **B** from `1` → `0` and **E (directly below)** from `0` → `1`.  
- **Trajectory H09, Step 5**: Clicking **F (g1)** (value `0`) toggled **F** from `0` → `1` and **I (directly below)** from `1` → `0`.  

**Unresolved Cases**:  
- No observation of clicking a g1 cell with value `0`. Whether the rule applies symmetrically (e.g., toggling neighbors when the cell is `0`) remains untested.

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell toggles **only itself**, regardless of its current state.  
**Evidence**:  
- **Trajectory H09, Step 1**: Clicking **C (g2)** (value `0`) toggled **C** from `0` → `1`.  
- **Trajectory H09, Step 3**: Clicking **C (g2)** (value `1`) toggled **C** from `1` → `0`.  

**Unresolved Cases**:  
- No observation of g2 cells affecting neighbors. The rule assumes no neighbor interaction, but this is not confirmed by other data.

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell toggles **itself** and the **cell to the right** (if within bounds).  
**Evidence**:  
- **Trajectory H09, Step 6**: Clicking **D (g3)** (value `1`) toggled **D** from `1` → `0` and **E (to the right)** from `1` → `0`.  

**Unresolved Cases**:  
- Only one observation exists. Clicking a g3 cell with value `0` (and whether it affects the right neighbor) is untested.

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s state** (0 or 1) **before** the click.  
3. **Apply the rule**:  
   - **g1**: Toggle the clicked cell and the cell directly below (if within bounds).  
   - **g2**: Toggle only the clicked cell.  
   - **g3**: Toggle the clicked cell and the cell to the right (if within bounds).  
4. **Clip changes at board boundaries** (no out-of-bounds updates).  
5. **Apply all changes simultaneously** using the original board state before the click.  

**Note**: These rules are inferred from the trajectory **H09** and may not account for unobserved scenarios (e.g., g1/g3 clicks on 0s, or edge cases like clicking the rightmost or bottommost cells).
