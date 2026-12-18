# Predict Board After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell, considering its pre-click value and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value from the original board state.
2. Determine neighbor update rules based on the glyph type and clicked cell's value.
3. Calculate new cell values using the original board state for all affected cells.
4. Construct the final board state with simultaneous updates.

## Retrieved Lessons
- **toggle-cell**: Flips the clicked cell's value (0 ↔ 1) using the original board state.
- **state-prediction-p03-h07**: For **g1**, toggle the right neighbor (if within bounds). For **g2**, no neighbor interactions. For **g3**, no neighbor interactions.
- **state-prediction-p03-h20**: Glyph-specific neighbor updates are applied based on the clicked cell's value and original neighbor values.

## Execution Checklist
1. **Identify Glyph and Value**: 
   - Clicked cell: **H** (row 3, column 2), glyph **g1**, pre-click value **1**.
2. **Apply Glyph Rules**:
   - **g1** rule: Toggle the clicked cell and its right neighbor (I).
   - Original values: H=1 (clicked), I=1 (neighbor).
3. **Calculate New Values**:
   - **H**: 1 → 0 (toggled).
   - **I**: 1 → 0 (toggled).
   - All other cells remain unchanged.
4. **Construct Final State**:
   - New board state: **111010100** (A=1, B=1, C=1, D=0, E=1, F=0, G=1, H=0, I=0).

## Cautions
- **Simultaneous Updates**: Changes are applied using the original board state, not intermediate values.
- **Neighbor Interactions**: Only the right neighbor (I) is affected for g1. Other glyphs (g2/g3) have no neighbor effects.
- **Boundary Handling**: Ensure right neighbor (I) is within bounds (it is, as column 3 is valid).

Current observations and environment feedback always override this skill.