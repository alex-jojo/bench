# Board State Prediction for P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the next board state after clicking a cell in a 3x3 grid with glyph-specific toggle rules, using the original board state for simultaneous updates.

## Possible Strategies
1. Verify clicked cell's glyph (g1/g2/g3) and value (0/1)
2. Apply glyph-specific toggle rules using atomic cell-value toggle
3. Calculate neighbor cell modifications according to transition rules
4. Maintain original board state for simultaneous updates

## Retrieved Lessons
- **toggle-cell-value**: Flips clicked cell's value (0 ↔ 1) as base operation
- **state-prediction-p03-h20**: Glyph-specific rules for g1/g2/g3
- **state-prediction-p03-h14**: Glyph-specific neighbor toggle application

## Execution Checklist
1. **Verify Click Context**:
   - Confirmed clicked cell: B (row 1, column 2)
   - Glyph: g1
   - Value before click: 1

2. **Apply g1 Rule for Value=1**:
   - Toggle clicked cell (B) via `toggle-cell-value`
   - Toggle right neighbor (C)
   - Toggle cell below (E)

3. **Simultaneous Update**:
   - Use original board state: 110011000
   - Calculate new values:
     - B (1 → 0)
     - C (0 → 1)
     - E (1 → 0)
   - Keep other cells unchanged

4. **Final State**:
   - A=1, B=0, C=1, D=0, E=0, F=1, G=0, H=0, I=0
   - Resulting board: 101001000

## Cautions
- Ensure all changes are based on the original board state (110011000)
- Handle boundary conditions: B is not on the bottom row (so E is valid), not on the right edge (so C is valid)
- Differentiate between glyph type (g1) and cell value (1) effects
- Avoid chained clicks by processing all changes simultaneously

Current observations and environment feedback always override this skill.