---
name: state-prediction-p08-h13
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

- **g1**: Clicking a `g1` cell flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
  - **Evidence**: Clicking `B` (g1, 0 → 1), `E` (g1, 1 → 0), and `I` (g1, 1 → 0) in the trajectory all resulted in the clicked cell flipping.  
  - **Application**: When a `g1` cell is clicked, its value toggles, and no neighbors change.  

- **g2**: Clicking a `g2` cell flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
  - **Evidence**: Clicking `C` (g2, 0 → 1), `G` (g2, 0 → 1), and `B` (g2, 0 → 1) in the trajectory all resulted in the clicked cell flipping.  
  - **Application**: When a `g2` cell is clicked, its value toggles, and no neighbors change.  

- **g3**: **Uncertain**. No clicks on `g3` cells were observed in the trajectory. The initial state has `g3` cells (`A`, `F`, `H`) with values `0`, `0`, and `1`, respectively. No evidence exists to determine the rule for `g3`.  
  - **Unresolved Cases**: The rule for `g3` cannot be inferred from the provided data. Further observations are required.  

**Application Procedure:**  
1. [reuse skill: cell-flip-atomic | when: clicking a g1, g2, or g3 cell | provides: flip operation]  
2. For **g1** and **g2**, the atomic skill ensures the clicked cell toggles (0 ↔ 1) without neighbor effects.  
3. For **g3**, no rule can be determined from the provided data.  

**Citations:**  
- Trajectory H13: All `g1` and `g2` clicks resulted in the clicked cell flipping.  
- No `g3` clicks or changes were observed in the trajectory.  

**Uncertainty:**  
- The rule for `g3` remains unresolved due to lack of observed data.

# Cell Flip Atomic Operation  

## Purpose  
Flips the value of a clicked cell (0→1 or 1→0) without modifying neighboring cells.  

## When to Use  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires toggling a single cell's state independently.  

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

## Workflow  
1. [reuse skill: cell-flip-atomic | when: clicking a g1, g2, or g3 cell | provides: flip operation]  
2. The atomic skill handles the core flip logic (0 ↔ 1) for all glyphs.  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Ensure no changes occur to adjacent cells.  

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied.  

## Output  
- The clicked cell's value is flipped (0↔1).  
- All other cells remain unchanged.
