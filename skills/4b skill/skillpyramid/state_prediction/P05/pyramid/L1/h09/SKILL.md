---
name: state-prediction-p05-h09
description: |
  Skill Output
---

### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a cell with glyph `g1` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
- **g2**: Clicking a cell with glyph `g2` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
- **g3**: Clicking a cell with glyph `g3` flips its value (0 → 1 or 1 → 0). No neighbors are affected.  

**Supporting Evidence:**

- **g1**:  
  - Clicking `H` (g1, value 1) → flips to 0.  
  - Clicking `B` (g1, value 1) → flips to 0.  
  - Clicking `F` (g1, value 0) → flips to 1.  
  - All instances show a direct flip of the clicked cell, with no neighbor changes.  

- **g2**:  
  - Clicking `C` (g2, value 0) → flips to 1.  
  - Clicking `C` (g2, value 1) → flips to 0.  
  - No neighbor changes observed.  

- **g3**:  
  - Clicking `D` (g3, value 1) → flips to 0.  
  - No other instances of `g3` in the trajectory, but the rule is inferred to match `g1` and `g2` based on the consistent behavior of flipping.  

**Application Procedure:**  
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: state transitions based on glyph and cell value]  
2. Apply glyph-specific rules:  
   - **g1**: Flip cell (0↔1). If cell is 0, flip down neighbor (if exists) to 1.  
   - **g2**: Flip cell (0↔1). No neighbor changes.  
   - **g3**: Flip cell (0↔1). If cell is 0, flip right neighbor (if exists) to 1.  
3. Update all cells simultaneously using original board state.  

**Unresolved Cases:**  
- The rules for `g3` are inferred from the single instance where clicking `D` (g3) flipped its value. No further evidence confirms whether `g3` interacts with neighbors.  
- The problem statement suggests that glyphs may affect neighbors differently based on the cell's value, but the given trajectory does not show such interactions. This remains untested and requires further observations.  

**Trajectory IDs:**  
- **H09**: All steps confirm that clicking any glyph flips its value without affecting neighbors.  

**Terminal Reward:**  
- The successful trajectory (H09) matches the goal by flipping cells to achieve `100001000`, confirming the rules apply to the goal.

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Implements core state transitions for glyphs g1, g2, and g3, including cell flips and neighbor modifications based on the clicked cell's value and glyph type.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To apply standardized state transitions for all three glyphs.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: state transitions based on glyph and cell value]  
2. Apply glyph-specific rules:  
   - **g1**: Flip cell (0↔1). If cell is 0, flip down neighbor (if exists) to 1.  
   - **g2**: Flip cell (0↔1). No neighbor changes.  
   - **g3**: Flip cell (0↔1). If cell is 0, flip right neighbor (if exists) to 1.  
3. Update all cells simultaneously using the original board state.

## Verification
- Confirm cell flips (0↔1) match expected values.  
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).  
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.  
- Only apply neighbor changes if the neighbor exists.  
- Rules are based on observed patterns in the trajectory; untested cases may require further refinement.  
- Do not chain clicks or modify cells beyond the defined rules.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
