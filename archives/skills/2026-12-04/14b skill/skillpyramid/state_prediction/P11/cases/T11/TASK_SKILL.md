# Predict Glyph Transition for P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a specific cell (glyph g3, position H) with a known value (0) in a 3×3 grid puzzle.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using original board state for simultaneous updates.

## Retrieved Lessons
- **cell-toggle**: Toggle operation affects cell and neighbors based on value
- **state-prediction-p11-h14**: Glyph transition rules for P11 instance (g3 toggles self and right cell when 0)
- **state-prediction-p11-h16**: g3 toggles self and right cell when 0 (I is right of H)

## Execution Checklist
1. **Identify clicked cell**: Button H (row 3, column 2), glyph g3, value 0
2. **Apply g3 transition rule for 0**:
   - Toggle H (0 → 1)
   - Toggle cell to the right (I, column 3) if in bounds
3. **Boundary clipping**: I is valid (column 3), so toggle I (1 → 0)
4. **Simultaneous update**: Use original board state (011111001) for all changes
5. **Final board**: 011111010 (A-I values: 0,1,1,1,1,1,0,1,0)

## Cautions
- Assumes no untested rules for g3 on 0 (fully supported by observations)
- No chained clicks or neighbor effects beyond specified rules
- Boundary clipping ensures no out-of-bounds modifications

Current observations and environment feedback always override this skill.