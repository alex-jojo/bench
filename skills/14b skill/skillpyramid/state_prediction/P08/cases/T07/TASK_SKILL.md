# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state prediction for Instance P08 after clicking a cell with specific glyph and value

## Possible Strategies
Apply glyph-specific transition rules using original board values, with special handling for clicked cell value (0/1) and neighbor interactions

## Retrieved Lessons
- **state-prediction-p08-h11**: Confirms g2 rules depend on cell value (0/1)
- **state-prediction-p08-h01**: Provides detailed g2 rules for 0/1 values
- **state-prediction-p08-h12**: Contains comprehensive glyph rules including g2 self-flip behavior

## Execution Checklist
1. Identify clicked cell's glyph and value from the board state
2. Retrieve glyph-specific transition rules:
   - **g2**: If cell value is 1 → flip self only
   - If cell value is 0 → flip self and left neighbor (if within bounds)
3. Apply the rule to the original board state
4. Generate final board state with changes applied simultaneously

## Cautions
- Rules depend on original cell value (0/1) before click
- Neighbor effects only occur for g2 when cell value is 0
- All changes apply to original board state simultaneously
- No chained clicks or additional interactions

Current observations and environment feedback always override this skill.