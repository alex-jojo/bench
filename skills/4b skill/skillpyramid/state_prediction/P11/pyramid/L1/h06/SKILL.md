---
name: state-prediction-p11-h06
description: |
  When to use state-prediction-p11-h06.
---

# Skill: State Transition Rules for Glyphs g1, g2, g3

## Purpose  
Toggle a clicked cell's value between 0 and 1, with additional neighbor-based updates based on glyph-specific rules.

## When to Use  
When a cell is clicked and neighbor-based rules are applicable for its glyph (g1, g2, or g3).

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  
- The glyph's neighbor update rules.

## Workflow  
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Cell Value**: Note the original value of the clicked cell (0 or 1).  
3. [reuse skill: base-cell-flip | when: cell is clicked and no neighbor rules are applicable | provides: flip clicked cell (0 ↔ 1)]  
4. **Determine Stencil**: Based on the cell's position, identify affected neighbors (e.g., right, left, up, down).  
5. **Update Neighbors**:  
   - For each neighbor, use the **clicked cell value** and **neighbor's original value** to determine the final value using the glyph's neighbor_table.  
   - For example, if the glyph is g1 and the clicked cell is 0 with a neighbor of 1, the neighbor becomes 1.  
6. **Clip Boundaries**: Ensure no cells are updated beyond the board's edges.  
7. **Simultaneous Updates**: Apply all changes based on the original board state before the click.  

## Evidence and Uncertainty  
- **g1** rules are consistent in steps where it was clicked (e.g., F in step 4).  
- **g2** rules are supported by steps where it was clicked (e.g., C in step 2, E in step 5).  
- **g3** rules are partially supported by steps (e.g., A in step 1, I in step 3), but there is ambiguity in the neighbor updates due to differing stencil effects. Further observations would clarify g3's behavior in edge cases.  

## Unresolved Cases  
- The behavior of g3 when clicked on edge cells (e.g., A, I) may depend on the stencil, which is not fully determined by the provided trajectories. Additional clicks on g3 in different positions would help resolve this.
