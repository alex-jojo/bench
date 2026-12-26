# Predict Glyph Toggle State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with a specific glyph and pre-click value, using glyph-specific toggle rules.

## Possible Strategies
Apply glyph-specific neighbor toggles based on pre-click value (0/1), using original board state for simultaneous updates. For g2, only toggle the clicked cell with no neighbor effects.

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Provides core logic for value-dependent glyph toggles. For g2, no neighbor effects regardless of value.
- **state-prediction-p02-h19**: Demonstrates that g2 toggles only the clicked cell, with no neighbor effects.

## Execution Checklist
1. Confirm the clicked cell (D) is g2 and has pre-click value 0
2. Toggle the clicked cell's value (0 → 1)
3. Apply no neighbor effects for g2
4. Clip changes at board boundaries (no out-of-bounds operations)
5. Apply all changes simultaneously using original board state

## Cautions
- Only the clicked cell (D) is modified; all other cells remain unchanged
- g2 has no neighbor effects regardless of pre-click value
- Use original board state values for all calculations
- Ensure no chained clicks are triggered

Current observations and environment feedback always override this skill.