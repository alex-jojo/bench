# Predict G1 Click Effect on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a g1 glyph on a 0-value cell in Instance P12, following glyph-specific transition rules

## Possible Strategies
1. Toggle the clicked cell's value using the cell-toggle operation
2. Apply g1-specific neighbor modification rules based on observed patterns
3. Clip changes at board boundaries and apply all changes simultaneously

## Retrieved Lessons
- **cell-toggle**: Fundamental operation for inverting cell values (0 ↔ 1) when a cell is clicked
- **state-prediction-p12-h11**: Glyph-specific rules where g1 toggles itself when value is 0 and toggles itself + cell below when value is 1
- **state-prediction-p12-h12**: Confirmed that g2 and g3 only toggle themselves, while g1 requires special handling

## Execution Checklist
1. Confirm the clicked cell (F) has value 0 using the initial board state "011110101"
2. Execute [reuse skill: cell-toggle | when: cell click | provides: base value inversion] to flip F from 0 → 1
3. Apply g1-specific neighbor modification rules:
   - When value is 0: Toggle only the clicked cell (no neighbor effects)
   - When value is 1: Toggle clicked cell and cell below (if within bounds)
4. Clip changes at board boundaries (no out-of-bounds modifications)
5. Apply all changes simultaneously using the original board state

## Cautions
- The rule for g1 on 0-value cells is based on inferred patterns from limited observations
- No neighbor effects are triggered for g1 when value is 0
- Changes must be applied simultaneously using original state values
- Boundary clipping is required for any potential out-of-bounds modifications

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle | when: the workflow needs cell-toggle | provides: Toggle the clicked cell's value between 0 and 1]