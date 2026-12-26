# Predict Board State for Instance P04 (g1 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell on instance P04, applying the known transition rules for glyph g1.

## Possible Strategies
Apply the glyph-specific transition rule for g1: flipping only the clicked cell regardless of its original value (0 or 1). No neighbors are affected.

## Retrieved Lessons
- **state-prediction-p04-h08**: Confirms that clicking a g1 cell flips only the clicked cell (0→1 or 1→0) with no neighbor effects.
- **state-prediction-p04-h20**: Reinforces that g1 toggles only itself, regardless of original value (0 or 1).

## Execution Checklist
1. **Identify the clicked cell**: Button G (row 3, column 1) with glyph g1.
2. **Check original value**: The board before click is `010011000`, so G (position 7) has value `0`.
3. **Apply g1 rule**: Flip the clicked cell (G) from `0` to `1`. No neighbors are affected.
4. **Construct new board state**: Update position G (7th character) from `0` to `1`, leaving all other cells unchanged.

## Cautions
- This skill assumes the rule for g1 is consistent across all values (0 and 1), as supported by h08 and h20.
- No neighbor updates are applied for g1, even if other skills (e.g., h11) suggest conditional behavior for g1=1. These discrepancies are resolved by prioritizing the most comprehensive rule from h08.
- Boundary checks are not required for g1, as its effect is limited to the clicked cell.

Current observations and environment feedback always override this skill.