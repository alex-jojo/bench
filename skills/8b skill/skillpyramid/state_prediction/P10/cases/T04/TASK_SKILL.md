# Predict Board State After G2 Click

## Purpose
Predicts the board state transition when clicking a g2 glyph cell with a known pre-click value of 1, applying glyph-specific neighbor interaction rules while maintaining boundary constraints.

## Possible Strategies
1. Confirm clicked cell E (row 2, column 2) has glyph g2 and pre-click value 1
2. Apply g2's transition rule for clicked value 1 using original board state
3. Calculate neighbor updates based on neighbor_table_00_01_10_11 using original values
4. Apply changes simultaneously to all affected cells

## Retrieved Lessons
- Use toggle-clicked-cell for value inversion (0 ↔ 1)
- Apply glyph-specific neighbor rules from state-prediction-p10-h17
- Maintain boundary handling from state-prediction-p10-h20
- Use original board state for all calculations as per state-prediction-p10-h14

## Execution Checklist
- Verify clicked cell E has glyph g2 and pre-click value 1
- Identify neighbor positions for cell E (A, B, C, D, F, G, H, I)
- For each neighbor, determine their original value from the board state
- Apply neighbor_table_00_01_10_11 using (clicked=1, neighbor) pairs
- Calculate new values for affected cells
- Keep all cells unchanged except those specified by the transition rule
- Clip at board boundaries for edge cells with fewer neighbors

## Cautions
- Assumes transition rules for g2 are defined in rules[glyph]
- Requires original board state for accurate calculations
- No neighbor modifications unless explicitly defined in transition rules
- Boundary cells (A, D, G, I) have reduced neighbor counts

Current observations and environment feedback always override this skill.