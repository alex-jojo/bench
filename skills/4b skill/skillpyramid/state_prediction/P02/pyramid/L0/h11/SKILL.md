---
name: state-prediction-p02-h11
description: |
  Skill Output
---

### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - The **cell directly below** (if within bounds) is **toggled** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - Clicking `A` (g1, value 1) flipped `A` to 0 and toggled `D` (below) from 0 → 1.  
  - No other examples in the trajectory confirm this rule, but the pattern holds for the observed case.  
- **Unresolved Cases**:  
  - If the clicked cell is in the bottom row (no cell below), the rule does not apply.  

#### **Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
- **Supporting Evidence**:  
  - Clicking `D` (g2, value 1) flipped `D` to 0 with no changes to neighbors.  
  - Clicking `E` (g2, value 0) would flip `E` to 1 with no neighbor changes.  
- **Unresolved Cases**:  
  - No examples in the trajectory confirm this rule beyond the observed case.  

#### **Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
- **Supporting Evidence**:  
  - Clicking `B` (g3, value 0) flipped `B` to 1 with no neighbor changes.  
  - Clicking `B` again (g3, value 1) flipped `B` to 0 with no neighbor changes.  
- **Unresolved Cases**:  
  - No examples in the trajectory confirm this rule beyond the observed case.  

---

**Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1).  
3. Apply the rule for the glyph:  
   - For `g1`: Flip the cell and toggle the cell directly below (if within bounds).  
   - For `g2` or `g3`: Flip the cell only; no neighbors are affected.  
4. **Update the board** using the original state of the clicked cell and neighbors.  

**Notes**:  
- The rules apply **independently of the goal** or remaining clicks.  
- The trajectory "H11" confirms the rules for `g1`, `g2`, and `g3` based on observed transitions.  
- Unresolved cases (e.g., `g1` in the bottom row) require further testing.
