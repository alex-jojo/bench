---
name: state-prediction-p02-h14
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1**  
- **Rule**: Clicking a g1 cell flips its value. If the cell is `0`, it becomes `1`; if `1`, it becomes `0`.  
- **Supporting Evidence**:  
  - Clicking **H** (g1, value `0`) → `1` (Step 3).  
  - Clicking **F** (g1, value `0`) → `1` (Step 4).  
  - Clicking **A** (g1, value `0`) → `1` (Step 5).  

**g2**  
- **Rule**: Clicking a g2 cell flips its value. If the cell is `1`, it becomes `0`; if `0`, it becomes `1`.  
- **Supporting Evidence**:  
  - Clicking **E** (g2, value `1`) → `0` (Step 2).  

**g3**  
- **Rule**: Clicking a g3 cell flips its value. If the cell is `1`, it becomes `0`; if `0`, it becomes `1`.  
- **Supporting Evidence**:  
  - Clicking **I** (g3, value `1`) → `0` (Step 1).  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click.  
3. **Flip the cell's value** (0 → 1 or 1 → 0).  
4. **No changes to neighbors** (as observed in all steps).  

---

#### **Unresolved Cases**  
- The rules do not account for neighbor interactions, as no observed steps showed changes to neighbors.  
- The problem mentions stencils and neighbor tables, but the provided trajectory does not include evidence of such effects.  
- The terminal reward of `0` indicates the final state did not match the goal, but this does not clarify the rules for neighbor-based effects.  

#### **Citation**  
- Trajectory ID: `H14`  
- Observations: All clicks flipped the clicked cell's value, with no changes to neighbors.
