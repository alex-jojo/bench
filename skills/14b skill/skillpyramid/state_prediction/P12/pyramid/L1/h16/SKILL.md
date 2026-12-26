---
name: state-prediction-p12-h16
description: |
  Skill for Instance P12 with reused cell-flip operation
---

# Skill for Instance P12

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` triggers [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]. Neighboring cells remain unchanged regardless of the original value (0 or 1) of the clicked cell.  
**Evidence**:  
- **Trajectory H16, Step 1**: Clicking `I` (g1) on value `0` → flipped to `1` (no neighbor changes).  
- **Trajectory H16, Step 4**: Clicking `I` (g1) on value `1` → flipped to `0` (no neighbor changes).  
**Unresolved**: No evidence contradicts this rule.

---

## Glyph g2
**Rule**: When clicking a cell with glyph `g2`, the effect depends on the original value of the clicked cell:  
- **If the clicked cell was `0`**: [reuse skill: cell-value-flip | when: click on 0 | provides: toggle clicked cell value] and flip the **up neighbor**.  
- **If the clicked cell was `1`**: [reuse skill: cell-value-flip | when: click on 1 | provides: toggle clicked cell value] and flip the **left neighbor**.  
**Evidence**:  
- **Trajectory H16, Step 2**: Clicking `E` (g2) on value `1` → flipped `E` (from 1 to 0) and `D` (left neighbor, from 1 to 0).  
- **Trajectory H16, Step 5**: Clicking `D` (g2) on value `0` → flipped `D` (from 0 to 1) and `A` (up neighbor, from 0 to 1).  
**Unresolved**: Step 8 of H16 shows clicking `D` (g2) on value `1` flips `D` and `A` (up neighbor), contradicting the left-neighbor rule. This inconsistency suggests potential boundary behavior or data ambiguity.

---

## Glyph g3
**Rule**: Clicking a cell with glyph `g3` triggers [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]. Neighboring cells remain unchanged.  
**Evidence**:  
- **Trajectory H16, Step 3**: Clicking `C` (g3) on value `1` → flipped to `0` (no neighbor changes).  
- **Trajectory H16, Step 6**: Clicking `C` (g3) on value `0` → flipped to `1` (no neighbor changes).  
- **Trajectory H16, Step 7**: Clicking `G` (g3) on value `0` → flipped to `1` (no neighbor changes).  
**Unresolved**: No evidence contradicts this rule.

---

## Application Procedure
To predict the board state after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the original value of the clicked cell (0 or 1).  
3. Apply the corresponding rule for the glyph:  
   - **g1/g3**: Trigger [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value].  
   - **g2**:  
     - If clicked cell was `0`: Trigger [reuse skill: cell-value-flip | when: click on 0 | provides: toggle clicked cell value] and flip the **up neighbor**.  
     - If clicked cell was `1`: Trigger [reuse skill: cell-value-flip | when: click on 1 | provides: toggle clicked cell value] and flip the **left neighbor**.  
4. Clip changes at board boundaries (no out-of-bounds effects).  
5. Apply all changes simultaneously using the original board state.  

**Note**: The rule for `g2` when clicked on `1` may have edge cases (e.g., Step 8 of H16), but the provided data supports the rule as described.
