---
name: state-prediction-p07-h13
description: |
  Provisional Skill for Instance P07 using self-toggle abstraction
---

# Provisional Skill for Instance P07

## Glyph-Specific Rules
**Observations**:  
- Clicking **g1** (buttons G and C), **g2** (button H), or **g3** (button B) toggles the cell's value (0 ↔ 1) without affecting neighbors.  
  - **Trajectory H13**:  
    - Step 1: Click **G** (0 → 1).  
    - Step 2: Click **B** (1 → 0).  
    - Step 3: Click **C** (0 → 1).  
    - Step 4: Click **H** (0 → 1).  

**Supported Rule**:  
[reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle cell value 0↔1 without neighbor effects]

**Untested Possibilities**:  
- Does clicking a cell with value 1 affect neighbors? Not observed in this trajectory.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) **before** the click.  
3. [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle cell value 0↔1 without neighbor effects]  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at board boundaries** (no out-of-bounds effects).  

**Limitations**:  
- Relies on **cell-self-toggle** for core toggle behavior  
- No evidence of neighbor effects for any glyph in this trajectory  
- Rules for **g1**, **g2**, and **g3** are identical in observed behavior (toggle self)  
- Further data needed to confirm whether neighbor effects exist for different cell states
