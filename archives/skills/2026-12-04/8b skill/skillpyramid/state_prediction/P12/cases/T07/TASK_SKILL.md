# Glyph Transition Prediction for g2 Click (0 Value)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with pre-click value 0, applying state-dependent toggle rules with boundary clipping.

## Possible Strategies
1. Confirm clicked cell (D) has glyph g2 and pre-click value 0
2. Apply g2 transition rules: toggle itself and cell above (if exists)
3. Use original board state for simultaneous updates
4. Clip boundary interactions (no cell above for row 1)

## Retrieved Lessons
- Use state-dependent toggling for g2: 0-value toggles self and above cell
- Apply changes to original board state
- Clip boundary interactions (e.g., no cell above for row 1)

## Execution Checklist
- Verify clicked cell D has glyph g2 and pre-click value 0
- Toggle cell D (0→1) and cell above (A: 0→1)
- Keep all other cells unchanged
- Confirm no diagonal or chained interactions

## Cautions
- Same glyph may have different effects based on cell value
- Ensure all changes apply to original board state
- Clip boundary interactions properly (no cell above for row 1)
- Do not trigger chained clicks or use outdated state

Current observations and environment feedback always override this skill.