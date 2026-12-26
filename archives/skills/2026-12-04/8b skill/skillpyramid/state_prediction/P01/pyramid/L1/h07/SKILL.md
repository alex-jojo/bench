---
name: state-prediction-p01-h07
description: |
  Skill Output with cell toggle reuse
---

### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked and the cell is 0**: Flip itself to 1 via [reuse skill: cell-toggle-rule | when: cell is 0 | provides: toggle].  
  - **Evidence**: Clicking button **I** (g1, 0) changed it from 0 to 1.  
- **When clicked and the cell is 1**: Flip itself to 0 via [reuse skill: cell-toggle-rule | when: cell is 1 | provides: toggle].  
  - **Untested**: No examples in the trajectory.  

#### **Glyph g2 Transition Rules**
- **When clicked and the cell is 1**: Flip itself (via [reuse skill: cell-toggle-rule]) and the cell to the right.  
  - **Evidence**: Clicking button **G** (g2, 1) changed **G** and **H** from 1 to 0.  
- **When clicked and the cell is 0**: Flip itself (via [reuse skill: cell-toggle-rule]) and the cell to the left.  
  - **Untested**: No examples in the trajectory.  

#### **Glyph g3 Transition Rules**
- **When clicked and the cell is 1**: Flip itself (via [reuse skill: cell-toggle-rule]) and the cell to the left.  
  - **Evidence**: Clicking button **C** (g3, 1) changed **B** and **C** from 1 to 0.  
- **When clicked and the cell is 0**: Flip itself (via [reuse skill: cell-toggle-rule]) and the cell to the right.  
  - **Untested**: No examples in the trajectory.  

#### **Boundary Handling**
- **Edge cells**: If a cell is on the edge, the neighbor in the specified direction is ignored.  

#### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1/g2/g3).  
2. **Check its current value** (0 or 1) before the click.  
3. **Apply the core toggle** using [reuse skill: cell-toggle-rule].  
4. **Apply glyph-specific neighbor toggles** if applicable:  
   - For **g2** when value is 1: Toggle the cell to the right.  
   - For **g3** when value is 1: Toggle the cell to the left.  
5. **Simultaneously update all cells** using the original board state.  

#### **Unresolved Cases**
- **g1 when 1**: No evidence to confirm behavior.  
- **g2 when 0**: No evidence to confirm behavior.  
- **g3 when 0**: No evidence to confirm behavior.  

This skill applies to the observed rules in trajectory H07 and generalizes to other boards. Uncertainties remain for untested glyph states.
