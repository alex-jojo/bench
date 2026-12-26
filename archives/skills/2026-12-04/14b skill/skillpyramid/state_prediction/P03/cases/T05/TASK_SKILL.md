# Predict Glyph Click Outcome

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for a 3x3 grid puzzle where clicking a glyph toggles its value and potentially affects neighbors based on pre-click value and glyph type.

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, using original board state to compute simultaneous neighbor toggles.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Value-dependent neighbor toggling logic for g1 (right/down on 1), g2 (left/up on 1), g3 (self-only).
- **state-prediction-p03-h08**: Instance-specific confirmation that g1 toggles itself, right, and down when value is 1.
- **state-prediction-p03-h15**: Additional validation that g1 toggles right and down neighbors when value is 1.

## Execution Checklist
1. **Identify clicked cell**: Button B (row 1, column 2), glyph g1, pre-click value 1.
2. **Apply g1 transition rule for value 1**: Toggle self (B), right neighbor (C), and down neighbor (E).
3. **Clip at board boundaries**: All affected cells (B, C, E) are within bounds.
4. **Apply changes simultaneously**: Use original board state (111101110) for all toggles.
5. **Generate final board**:
   - A: 1 (unchanged)
   - B: 0 (toggled)
   - C: 0 (toggled)
   - D: 1 (unchanged)
   - E: 1 (toggled)
   - F: 1 (unchanged)
   - G: 1 (unchanged)
   - H: 1 (unchanged)
   - I: 0 (unchanged)

## Cautions
- Assumes no chained reactions or secondary effects beyond initial toggle.
- Rules apply independently of remaining clicks or goals.
- Neighbor effects are strictly value-dependent and glyph-specific (e.g., g1 ≠ g2 ≠ g3).

Current observations and environment feedback always override this skill.