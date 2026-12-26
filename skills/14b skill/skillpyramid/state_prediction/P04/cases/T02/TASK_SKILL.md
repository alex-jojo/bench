# Predict Board State After Clicking Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the new board state after clicking a specific cell in instance P04 using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using original board values, ensuring simultaneous updates without chaining.

## Retrieved Lessons
- **state-prediction-p04-h08**: Transition rules for glyphs g1, g2, g3. For g2, clicking a 1 flips the clicked cell, right neighbor, and down-left neighbor.
- **state-prediction-p04-h11**: Neighbor effect calculation methodology. For g2, flipping depends on original value.
- **state-prediction-p04-h19**: Board state update synchronization. Apply changes simultaneously using original board state.

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2), glyph g2, original value 1.
2. **Apply g2 transition rule**: When g2 is 1, flip the clicked cell (B), right neighbor (C), and down-left neighbor (D).
3. **Determine original values**:
   - B: 1 (original)
   - C: 1 (original)
   - D: 1 (original)
4. **Flip affected cells**:
   - B: 1 → 0
   - C: 1 → 0
   - D: 1 → 0
5. **Maintain other cells unchanged**:
   - A: 0, E: 0, F: 1, G: 1, H: 1, I: 1
6. **Construct new board state**: 000001111

## Cautions
- Rules for g2 when clicked on 1 are derived from observed evidence (H08) but may vary in unobserved cases.
- Ensure neighbor updates are based on original board values before any changes.
- Boundary clipping applies if neighbors are out of bounds (e.g., no left neighbor for column 1).

Current observations and environment feedback always override this skill.