# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid with glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on the original board state, using simultaneous updates.

## Retrieved Lessons
- **state-prediction-p02-h01**: Conflicting rules for g1 (flips self, above, and below vs. self and below only). Prioritize instance-specific rules.
- **state-prediction-p02-h03**: Instance-specific rules for P02: g1 (value 1) flips self and down neighbor; g2 (value 1) flips self only; g3 (value 1) flips self and right neighbor.
- **state-prediction-p02-h12**: g1 (value 1) flips self and down neighbor (consistent with h03).

## Execution Checklist
1. **Identify clicked cell**: Button A (row 1, column 1), glyph g1, value 1.
2. **Apply g1 rule for value 1**: Flip the clicked cell (A) and its down neighbor (D).
3. **Clip at boundaries**: No cell above A (row 1), so only flip A and D.
4. **Update board state**:
   - Original board: 100111101 (A=1, D=1)
   - After flip: A=0, D=0 → New board: 000011101

## Cautions
- Conflicting rules for g1 in different skills; use instance-specific rules from h03.
- Assume simultaneous updates using original values (no chaining).
- Boundary clipping applies (no effect for out-of-bounds neighbors).

Current observations and environment feedback always override this skill.