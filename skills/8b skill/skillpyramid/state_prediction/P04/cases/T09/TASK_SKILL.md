# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 0, applying glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and value (0) before the click.
2. Apply the g3 rule for value 0: toggle the clicked cell and its left neighbor (if exists).
3. Calculate simultaneous updates using the original board state.
4. Clip at boundaries and ensure no chained interactions.

## Retrieved Lessons
- **glyph-specific rules**: g3 cells with value 0 toggle self and left neighbor (state-prediction-p04-h18).
- **simultaneous updates**: All changes are applied using the original board state (state-prediction-p04-h12).
- **boundary clipping**: No out-of-bounds modifications (state-prediction-p04-h05).

## Execution Checklist
1. **Identify Glyph and Value**: Confirm clicked cell A has glyph g3 and value 0.
2. **Apply Rule for g3 0-click**: 
   - Toggle cell A (0→1).
   - Check for left neighbor (none, column 1).
3. **Simultaneous Updates**: Apply changes using the original board state (010110010).
4. **Boundary Handling**: No left neighbor exists, so only cell A is toggled.
5. **Final State**: New board state is 110110010.

## Cautions
- Ensure rules are applied to the original board state, not the updated one.
- Avoid assuming neighbor interactions beyond explicitly defined rules.
- No chained clicks or delayed effects are triggered.