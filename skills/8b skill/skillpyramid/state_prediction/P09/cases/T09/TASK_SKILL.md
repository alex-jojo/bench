# Glyph-Specific Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-based cell with state-dependent transition rules, applying simultaneous updates and boundary constraints.

## Possible Strategies
1. Verify the clicked cell's value (0/1) before the click
2. Apply g2 glyph's state-dependent adjacency transformation
3. Maintain simultaneous state updates with boundary clipping
4. Preserve unchanged cells not affected by the click

## Retrieved Lessons
- **state-prediction-p09-glyph-toggle**: Use g2's 0-state rule (toggle self and left neighbor) with boundary checks. Confirm toggles match observed patterns in trajectory H01-H20.

## Execution Checklist
- Confirm clicked cell (F) has glyph g2 and value 0
- Identify affected cells: self (F) and left neighbor (E)
- Toggle values in original state: 
  - E (0 → 1)
  - F (0 → 1)
- Maintain all other cells (A=1, B=1, C=1, D=1, G=0, H=1, I=0)
- Validate boundary handling (no out-of-bounds neighbors)

## Cautions
- Ensure simultaneous updates using original state (not modified values)
- Verify left neighbor exists for column 3 (E is valid)
- No cascading effects from chained clicks
- Unresolved cases (e.g., g1 diagonal toggles) remain speculative

Current observations and environment feedback always override this skill.