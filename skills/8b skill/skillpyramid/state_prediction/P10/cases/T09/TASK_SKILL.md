# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell based on its pre-click value and position.

## Possible Strategies
1. Identify the glyph and pre-click value of the clicked cell
2. Apply glyph-specific transition rules for the clicked cell's glyph and value
3. Calculate the new board state by updating the clicked cell and its neighbors

## Retrieved Lessons
- **toggle-cell-value**: Base operation for flipping cell values (0 ↔ 1)
- **state-prediction-p10-h18**: Glyph-specific rules for g2 (toggle cell and right neighbor if not on right edge)
- **state-prediction-p10-h11**: Glyph-specific rules using toggle operation for neighbor interactions

## Execution Checklist
1. **Identify clicked cell**: Button F (row 2, column 3) with glyph g2
2. **Check pre-click value**: Value is 1
3. **Apply g2 rule for value 1**: 
   - Toggle clicked cell (F) from 1 → 0
   - Check if right neighbor exists (no, since column 3 is rightmost)
4. **Update board state**:
   - Keep all cells unchanged except F
   - New state: 1 0 1 0 1 0 0 0 1 (positions A-I)

## Cautions
- Assumes g2 rules for value 1 only affect the clicked cell when on the right edge
- No neighbor toggling occurs for rightmost g2 cells
- Actual rules may vary if additional state transitions are observed

Current observations and environment feedback always override this skill.