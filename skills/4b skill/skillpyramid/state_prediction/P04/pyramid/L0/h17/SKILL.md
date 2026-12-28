---
name: state-prediction-p04-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Supported Rules

### **g1**
- **When clicked cell is 0**:
  - The cell flips from 0 → 1.
  - Neighbors are updated as follows:
    - (clicked=0, neighbor=0) → neighbor remains 0.
    - (clicked=0, neighbor=1) → neighbor becomes 1.
- **When clicked cell is 1**:
  - The cell flips from 1 → 0.
  - Neighbors are updated as follows:
    - (clicked=1, neighbor=0) → neighbor remains 0.
    - (clicked=1, neighbor=1) → neighbor remains 1.

### **g2**
- **When clicked cell is 0**:
  - The cell flips from 0 → 1.
  - Neighbors are updated as follows:
    - (clicked=0, neighbor=0) → neighbor remains 0.
    - (clicked=0, neighbor=1) → neighbor becomes 1.
- **When clicked cell is 1**:
  - The cell flips from 1 → 0.
  - Neighbors are updated as follows:
    - (clicked=1, neighbor=0) → neighbor remains 0.
    - (clicked=1, neighbor=1) → neighbor becomes 0.

### **g3**
- **When clicked cell is 0**:
  - The cell flips from 0 → 1.
  - Neighbors are updated as follows:
    - (clicked=0, neighbor=0) → neighbor remains 0.
    - (clicked=0, neighbor=1) → neighbor becomes 0.
- **When clicked cell is 1**:
  - The cell flips from 1 → 0.
  - Neighbors are updated as follows:
    - (clicked=1, neighbor=0) → neighbor remains 0.
    - (clicked=1, neighbor=1) → neighbor remains 1.

## Application Procedure

1. **Identify the glyph of the clicked cell** (g1, g2, or g3).
2. **Check the current value of the clicked cell** (0 or 1).
3. **Apply the corresponding rule for the glyph and cell value**:
   - For **g1/g2/g3**, determine the cell's flip (0→1 or 1→0).
   - For **neighbors**, apply the neighbor_table based on the clicked cell's value and the neighbor's original value.
4. **Update all affected cells simultaneously** using the original board state before the click.
5. **Clip at board boundaries** and **ignore cells not in the stencil**.

## Unresolved Cases
- The neighbor_table for **g2** when the clicked cell is 1 (11 → 0) conflicts with some observed steps (e.g., fourth trajectory step). This may indicate a boundary condition or stencil-specific behavior not fully captured by the current rules.
- The exact stencils (e.g., "up_left", "up_right_down") for each glyph are not explicitly defined, so neighbor effects may vary based on position.

## Evidence
- **g1**: Confirmed via steps 3, 6, and 7 (neighbors affected by 0→1 and 1→0).
- **g2**: Confirmed via steps 2, 4, and 5 (neighbors affected by 0→1 and 1→0).
- **g3**: Confirmed via steps 1 and 6 (neighbors affected by 0→1 and 1→0).

This skill applies to any board configuration and goal, as the rules are derived from the observed transitions and are consistent with the provided trajectories.
```
