---
name: state-prediction-p02-h08
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Evidence**: Clicking g1 (cell F) when its value was 0 (step 1) flipped it to 1. Clicking g1 again when its value was 1 (step 3) flipped it back to 0.  
**Rule**: When a g1 cell is clicked, it flips its own value (0→1 or 1→0). No neighbor changes were observed in this trajectory.  
**Application**: Flip the clicked g1 cell.  
**Uncertainty**: No neighbor interactions were observed in this trajectory. Further data may reveal neighbor dependencies.

## Glyph g2
**Evidence**: Clicking g2 (cells C and D) when their values were 1 (steps 2 and 4) flipped them to 0.  
**Rule**: When a g2 cell is clicked, it flips its own value (0→1 or 1→0). No neighbor changes were observed in this trajectory.  
**Application**: Flip the clicked g2 cell.  
**Uncertainty**: No neighbor interactions were observed in this trajectory. Further data may reveal neighbor dependencies.

## Glyph g3
**Evidence**: Clicking g3 (cells B and G) when their values were 0 (steps 5 and 6) flipped them to 1.  
**Rule**: When a g3 cell is clicked, it flips its own value (0→1 or 1→0). No neighbor changes were observed in this trajectory.  
**Application**: Flip the clicked g3 cell.  
**Uncertainty**: No neighbor interactions were observed in this trajectory. Further data may reveal neighbor dependencies.

## Summary
All observed transitions involve only the clicked cell flipping its value. Neighbor interactions are not evident in the provided trajectory. This skill applies to the given instance but may require refinement with additional data to confirm or revise neighbor rules.
