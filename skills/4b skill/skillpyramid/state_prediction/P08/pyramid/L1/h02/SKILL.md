---
name: state-prediction-p08-h02
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **Transition Rule**: When clicked, the cell **flips** (0→1 or 1→0) **only if at least one neighbor is 1**. If no neighbors are 1, the cell remains unchanged.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking `I` (g1, value 0) with neighbor `G` (1) caused `I` to flip to 1.  
  - **Step 5**: Clicking `I` (g1, value 0) with neighbors `G` (0) and `H` (0) caused no change.  
  - **Step 6**: Clicking `H` (g1, value 0) with neighbor `G` (0) and `I` (0) caused no change (but this was not tested directly for g1).  
- **Unresolved Cases**: The rule depends on the presence of at least one neighbor with value 1. If the clicked cell is 1 and neighbors are 1, it flips to 0. If the clicked cell is 1 and neighbors are 0, it flips to 0 (as seen in step 3 for g2, but not tested for g1).  

**g2 and g3**  
- [reuse skill: cell-flip-atomic | when: clicked cell is g2 or g3 | provides: flip operation]

**Note**: The rules apply simultaneously to all affected cells based on the original state before the click. Boundary conditions (e.g., corner cells) are handled by clipping, but no neighbors are considered for g1 in cases where all neighbors are 0.  

**Unverified Assumptions**:  
- The rule for g1 may vary if the clicked cell is 1 and neighbors are 0 (e.g., step 7 for g3).  
- The rule for g1 is not tested in scenarios where the clicked cell is 1 and neighbors are 0.  

---

#### **Application Procedure**  
1. **For g1**:  
   - Check the clicked cell's value and its neighbors.  
   - If the clicked cell is 0 and at least one neighbor is 1, flip it to 1.  
   - If the clicked cell is 1 and at least one neighbor is 1, flip it to 0.  
   - If no neighbors are 1, leave the cell unchanged.  

2. **For g2 and g3**:  
   - [reuse skill: cell-flip-atomic | when: clicked cell is g2 or g3 | provides: flip operation]  

**Note**: The rules apply simultaneously to all affected cells based on the original state before the click. Boundary conditions (e.g., corner cells) are handled by clipping, but no neighbors are considered for g1 in cases where all neighbors are 0.  

**Unverified Assumptions**:  
- The rule for g1 may vary if the clicked cell is 1 and neighbors are 0 (e.g., step 7 for g3).  
- The rule for g1 is not tested in scenarios where the clicked cell is 1 and neighbors are 0.  

---

#### **Purpose**  
Applies specific transition rules for glyphs g1, g2, and g3 based on cell values and neighbor states.

#### **When to Use**  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires toggling a single cell's state independently.  

#### **Inputs / Expected Context**  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

#### **Workflow**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **For g1**:  
   - Check the cell's neighbors.  
   - Apply the neighbor-dependent flip rule.  
4. **For g2 and g3**:  
   - [reuse skill: cell-flip-atomic | when: clicked cell is g2 or g3 | provides: flip operation]  

#### **Verification**  
- Confirm the clicked cell's value toggles (0→1 or 1→0) for g2 and g3.  
- Ensure no changes occur to adjacent cells for g2 and g3.  
- Verify neighbor-dependent behavior for g1.  

#### **Constraints / Guardrails**  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied for g2 and g3.  

#### **Output**  
- The clicked cell's value is flipped (0↔1) for g2 and g3.  
- For g1, the value is flipped only if at least one neighbor is 1.  
- All other cells remain unchanged.
