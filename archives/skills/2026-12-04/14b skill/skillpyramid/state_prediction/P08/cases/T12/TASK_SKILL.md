# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph cell (g3) with a known value (0) on a 3x3 grid.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Apply the glyph-specific transition rule for g3 with value 0
3. Calculate simultaneous changes using the original board state
4. Generate new board state by toggling the clicked cell and applying neighbor rules

## Retrieved Lessons
- **toggle-cell-value**: Provides foundation for value manipulation (0 ↔ 1)
- **state-prediction-p08-h02**: Contains glyph transition rules for g1/g2/g3 (g3 toggles self when 0)
- **state-prediction-p08-h18**: Demonstrates board state prediction workflow with neighbor rules

## Execution Checklist
1. **Identify clicked cell**: Button H (row 3, column 2) with glyph g3
2. **Check cell value**: Confirmed as 0 from initial observation
3. **Apply transition rule**: 
   - For g3 with value 0: Toggle the clicked cell itself (no neighbor changes)
   - Use [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell value]
4. **Calculate new state**:
   - Original board: 0 1 0 0 0 1 0 0 1
   - Toggle H (position 8) from 0 → 1
   - No neighbor changes required for g3 with value 0
5. **Generate new board**: 0 1 0 0 0 1 0 1 1

## Cautions
- Glyph-specific rules for g3 with value 1 are untested in this trajectory
- Neighbor changes are only applied when explicitly defined by glyph rules
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-value | when: the workflow needs toggle-cell-value | provides: Toggle the clicked cell's value between 0 and 1]