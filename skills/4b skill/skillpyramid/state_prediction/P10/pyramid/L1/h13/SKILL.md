---
name: state-prediction-p10-h13
description: |
  When to use state-prediction-p10-h13.
---

# Skill for Instance P10

## Supported Rules

### Glyph g1
- **Transition Rule**: When clicked, the cell flips (0→1, 1→0).
- **Neighbor Effects**: 
  - If the clicked cell is 0 and the neighbor is 0, the neighbor remains 0.
  - If the clicked cell is 0 and the neighbor is 1, the neighbor remains 1.
  - **Uncertain**: Effects for (1,0) and (1,1) are not observed in this instance.

### Glyph g2
- **Transition Rule**: When clicked, the cell flips (0→1, 1→0).
- **Neighbor Effects**:
  - If the clicked cell is 0 and the neighbor is 0, the neighbor remains 0.
  - If the clicked cell is 1 and the neighbor is 0, the neighbor becomes 1.
  - If the clicked cell is 1 and the neighbor is 1, the neighbor remains 1.
  - **Uncertain**: Effect for (0,1) is not observed in this instance.

### Glyph g3
- **Transition Rule**: When clicked, the cell flips (0→1, 1→0).
- **Neighbor Effects**:
  - If the clicked cell is 1 and the neighbor is 1, the neighbor becomes 0.
  - **Uncertain**: Effects for (0,0), (0,1), and (1,0) are not observed in this instance.

## Application Procedure

1. **Click a cell**:
   - Determine the glyph of the clicked cell.
   - [reuse skill: cell-flip-operation | when: click | provides: flip and neighbor effects]
   - For each neighbor:
     - Use the original state of the clicked cell and the neighbor.
     - Apply the neighbor_table_00_01_10_11 based on the glyph's rules.
     - Update the neighbor's value according to the rule.

2. **Boundary Handling**:
   - Clip at board boundaries; cells at edges have fewer neighbors.
   - Only apply rules to existing neighbors (e.g., corner cells affect only adjacent cells).

3. **Uncertain Cases**:
   - For unobserved neighbor effects, assume no change unless evidence contradicts this.
   - Note that rules may vary in untested scenarios.

## Evidence and Uncertainty

- **g1**: Confirmed effects for (0,0) and (0,1). Uncertain for (1,0) and (1,1).
- **g2**: Confirmed effects for (0,0), (1,0), and (1,1). Uncertain for (0,1).
- **g3**: Confirmed effect for (1,1). No data for other combinations.

This skill is grounded in the observed transitions from the trajectory but acknowledges unresolved cases where evidence is insufficient.
