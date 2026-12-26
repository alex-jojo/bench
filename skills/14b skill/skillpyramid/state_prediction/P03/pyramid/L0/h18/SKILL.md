---
name: state-prediction-p03-h18
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
**Rule**: Clicking a `g1` cell flips the clicked cell and its **right neighbor** (if within bounds).  
**Evidence**: In trajectory H18, clicking **H** (g1) on a `1` flipped **H** and **I** from `1` to `0`.  
**Application**: When a `g1` cell is clicked, flip the cell itself and its right neighbor. If the right neighbor is out of bounds (e.g., rightmost column), only the clicked cell is flipped.  

#### Glyph g2
**Rule**: Clicking a `g2` cell flips the clicked cell and its **left neighbor** (if within bounds).  
**Evidence**: In trajectory H18, clicking **C** (g2) on a `1` flipped **B** and **C** from `1` to `0`.  
**Application**: When a `g2` cell is clicked, flip the cell itself and its left neighbor. If the left neighbor is out of bounds (e.g., leftmost column), only the clicked cell is flipped.  

#### Glyph g3
**Rule**: Clicking a `g3` cell flips **only the clicked cell**.  
**Evidence**: In trajectory H18, clicking **D** (g3) on a `1` flipped **D** to `0`, and clicking **G** (g3) on a `0` flipped **G** to `1`.  
**Application**: When a `g3` cell is clicked, flip the cell itself. Neighboring cells remain unchanged.  

#### Unresolved Cases
- **g1 and g2**: The rules are inferred from single observations (clicked cells were `1`). The behavior for clicking a `0` is **not confirmed** and may differ.  
- **Boundary Conditions**: Rules for `g1` and `g2` assume neighbors exist. For edge cells, only the clicked cell is flipped.  

#### Summary
Use the above rules to predict board updates. Apply changes simultaneously using the original board state. No chained clicks or boundary clipping beyond neighbor checks.
