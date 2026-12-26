# Predict Board State After Clicking g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph with a known value, applying the glyph-specific transition rules.

## Possible Strategies
Apply the g2 transition rule: flip the clicked cell and its right neighbor (if within bounds) when the clicked cell is 1.

## Retrieved Lessons
- **state-prediction-p01-h18**: Confirms that clicking a g2 cell with value 1 flips the cell and its right neighbor. Evidence includes clicking G (g2, value 1) flipping G and H.
- **state-prediction-p01-h16**: Supports flipping the clicked g2 cell and its right neighbor when the cell is 1.

## Execution Checklist
1. Identify the clicked cell (G) and its glyph (g2) from the layout.
2. Check the clicked cell's original value (1) from the board state.
3. Apply the g2 rule: flip the clicked cell (G) and its right neighbor (H).
4. Update the board state using original values, clipping at boundaries (no right neighbor for column 3).
5. Ensure all changes are applied simultaneously without triggering chained clicks.

## Cautions
- Assumes the g2 rule is consistent across all instances (no evidence for boundary cases like column 3).
- Does not account for unresolved cases in other skills (e.g., g2 on 0 or g3 rules).
- Requires explicit transition rules; no rules are provided for other glyphs in this task.

Current observations and environment feedback always override this skill.