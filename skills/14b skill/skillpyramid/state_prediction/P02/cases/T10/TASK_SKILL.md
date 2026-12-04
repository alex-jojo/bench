# Glyph State Conditional Toggle for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P02 when clicking a g3 cell with value 1, applying glyph-specific neighbor toggles while preserving original board state for simultaneous computation.

## Possible Strategies
Use glyph-state-conditional-toggle to apply g3's transition rule based on pre-click value (1 in this case), updating neighbors while preserving original board state for simultaneous computation.

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Provides core toggle logic for glyph-specific neighbor effects
- **state-prediction-p02-h13**: Confirms g3 toggles self and right neighbor when value is 1
- **state-prediction-p02-h19**: Validates boundary clipping (no right neighbor for column 3)

## Execution Checklist
1. Verify clicked cell value is 1 (original state: position G=1)
2. Toggle clicked cell (G: 1→0) and its right neighbor (H: 0→1)
3. Clip changes at board boundaries (no right neighbor for column 3)
4. Apply all changes simultaneously using original board state
5. Confirm no chained clicks are triggered

## Cautions
- Must ensure simultaneous updates from original state
- Avoid assuming glyph rules beyond retrieved skill context
- Confirm neighbor boundaries before applying toggles (e.g., column 3 has no right neighbor)

Current observations and environment feedback always override this skill.