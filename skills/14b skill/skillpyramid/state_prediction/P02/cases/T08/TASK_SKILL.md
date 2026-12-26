# Predict Next Board State After Clicking g3 Button

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State transition prediction for a 3x3 grid board with glyph-based rules when clicking a g3 cell with value 1.

## Possible Strategies
Apply glyph-specific transition rules to determine neighbor updates based on clicked cell's original value and glyph. For g3 with value 1, flip the clicked cell and its down neighbor (if in bounds).

## Retrieved Lessons
- **state-prediction-p02-h13** provides the most specific rule for g3: when value is 1, flip clicked cell and down neighbor (if exists), else flip right neighbor.
- **state-prediction-p02-h07** shows empirical evidence of g3=1 flipping right neighbor when down neighbor exists.
- **state-prediction-p02-h03** and **h12** provide alternative rules but lack the specific boundary behavior observed in h13.

## Execution Checklist
1. Parse the initial board state "010111010" into individual cell values:
   - A=0, B=1, C=0, D=1, E=1, F=1, G=0, H=1, I=0
2. Identify the clicked cell (B) with glyph g3 and value 1.
3. Apply the rule from **state-prediction-p02-h13**:
   - Flip the clicked cell (B) from 1→0
   - Flip the down neighbor (E) from 1→0 (since E exists in row 2, column 2)
4. Leave all other cells unchanged as per the rule to apply changes simultaneously using the original board state.
5. Construct the new board state with updated values:
   - A=0, B=0, C=0, D=1, E=0, F=1, G=0, H=1, I=0 → "000101010"

## Cautions
- Conflicting rules exist in retrieved skills for g3=1 (some suggest flipping right neighbor, others down neighbor). This implementation follows the most specific instance-level rule (h13) with boundary-aware behavior.
- No evidence exists for g3=0 or unobserved edge cases (e.g., g3=1 in last row/column).
- Always clip at board boundaries if neighbors are out of bounds (not needed here as E is valid).

Current observations and environment feedback always override this skill.