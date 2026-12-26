---
name: state-prediction-p01-h05
description: |
  Skill for Instance P01: Glyph Transition Rules
---

# Skill for Instance P01: Glyph Transition Rules

## Glyph g1
**Evidence**: Clicking g1 when the cell is 0 flips it to 1 (observed in steps H05.2 and H05.3).  
**Rule**: When a g1 cell is clicked and its original value is 0, it flips to 1. No neighbors are affected.  
**Uncertainty**: The effect of clicking a g1 cell with value 1 is not observed in this trajectory.

## Glyph g2
**Evidence**: Clicking g2 toggles its value regardless of original state (observed in steps H05.1 and H05.4).  
**Rule**: When a g2 cell is clicked, it flips (0→1 or 1→0). No neighbors are affected.  
**Uncertainty**: None—consistent behavior observed across two clicks.

## Glyph g3
**Evidence**: No clicks on g3 cells (B, C, D) in the provided trajectory.  
**Rule**: Insufficient data to determine transition rules for g3.  
**Uncertainty**: Cannot infer behavior for g3 from this trajectory.

## Application Procedure
- **g1**: Flip the clicked cell to 1 if it was 0. No neighbor changes.  
- **g2**: Flip the clicked cell (regardless of current value). No neighbor changes.  
- **g3**: Not applicable in this trajectory. Requires additional observations.  

**Trajectory Cited**: H05 (steps 1–4).
