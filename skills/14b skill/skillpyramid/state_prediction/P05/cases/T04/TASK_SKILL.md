# Predict Board State After Clicking g2 (Button A)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a g2 glyph (button A) with initial value 0, using glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules for g2: when clicked on 0, toggle the clicked cell itself (no neighbor changes). Use original board state for simultaneous updates.

## Retrieved Lessons
- **state-prediction-p05-h13**: Confirms g2 toggles itself when clicked on 0, with no neighbor changes if up neighbor is invalid (edge case).
- **g2-self-toggle-and-g3-right-flip**: Defines g2 as self-toggle only, regardless of initial value.
- **state-prediction-p05-h11**: Confirms g2 only flips self when clicked on 0.
- **state-prediction-p05-h16**: Confirms g2 flips self when clicked on 0.

## Execution Checklist
1. **Identify clicked cell**: Button A (row 1, column 1), glyph g2, initial value 0.
2. **Apply g2 rule for 0**: Toggle clicked cell (A) from 0 → 1.
3. **No neighbor changes**: Since g2 clicked on 0 does not affect neighbors (confirmed across multiple skills).
4. **Use original board state**: "011110010" → Only modify cell A (index 0).
5. **Clip at boundaries**: No up neighbor for row 1, so no additional changes.

## Cautions
- Ensure no conflicting rules from other glyphs (g1/g3) are applied.
- Verify that g2's rule for 0 is consistently self-toggle only (no neighbor changes).
- Confirm no chained clicks or simultaneous updates from other cells.

Current observations and environment feedback always override this skill.