# Predict Board State After Clicking g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state-prediction for instance P06 when clicking a g2 cell with value 1

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using original board values, ensuring simultaneous updates without chained effects

## Retrieved Lessons
- state-prediction-p06-h03: Provides glyph-specific transition rules for g2 (when value=1, flip self, up, and left neighbors)
- state-prediction-p06-h10: Confirms flipping of self, up, and left neighbors for g2 with value 1
- state-prediction-p06-h06: Defines simultaneous update mechanism and boundary clipping

## Execution Checklist
1. Identify clicked cell H (row 3, column 2) with glyph g2 and value 1
2. Determine affected neighbors: self (H), up (E), and left (G)
3. Flip each affected neighbor using original values:
   - H (original 1) → 0
   - E (original 1) → 0
   - G (original 0) → 1
4. Apply changes simultaneously to original board state "010110010"
5. Clip changes at board boundaries (not applicable here)
6. Generate new board state with updates

## Cautions
- Must use original board values for all calculations
- Cannot assume rules for unstated glyphs
- Must handle boundary clipping for edge cells
- Must not trigger chained clicks

Current observations and environment feedback always override this skill.