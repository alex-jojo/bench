# Predict Board State After G2 Click (P07)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 in the P07 benchmark, applying glyph-specific transition rules and neighbor interactions.

## Possible Strategies
1. **Identify Glyph and Value**: Confirm the clicked button (F) has glyph g2 and value 1.
2. **Apply Transition Rules**: 
   - Toggle the clicked cell (F) using basic-flip.
   - Flip the diagonally down-left neighbor (H) based on g2 rules for value 1.
3. **Simultaneous Updates**: Apply changes using the original board state to ensure consistency.

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Provides the core toggle logic for g1/g2 cells.
- **state-prediction-p07-h19**: Specifies that g2 cells with value 1 flip their diagonally down-left neighbor.
- **state-prediction-p07-h05**: Emphasizes using the original board state for neighbor calculations.

## Execution Checklist
1. **Confirm Glyph**: Verify button F has glyph g2.
2. **Check Value**: Ensure the clicked cell (F) is 1.
3. **Toggle Clicked Cell**: Apply basic-flip to F (1 → 0).
4. **Flip Neighbor**: For g2 value 1, flip diagonally down-left neighbor H (1 → 0).
5. **Preserve Other Cells**: Leave all other cells unchanged.
6. **Validate Simultaneity**: Ensure all changes use the original board state (before click).

## Cautions
- **Rule Specificity**: g2 rules for value 1 require flipping the diagonally down-left neighbor, not other positions.
- **Original State Dependency**: All calculations must use the board state *before* the click.
- **Boundary Handling**: Ensure neighbors are within bounds (H is valid for F's position).
- **No Chained Effects**: Only the clicked cell and its specified neighbor are modified.

Current observations and environment feedback always override this skill.