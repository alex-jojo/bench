# Predict Next Board State for Instance P12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with a known glyph and pre-click value using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Apply the universal cell-value-flip operation to the clicked cell
3. Apply glyph-specific neighbor rules based on the original pre-click state
4. Clip changes at board boundaries and apply updates simultaneously

## Retrieved Lessons
- **cell-value-flip**: Provides atomic toggle operation for the clicked cell
- **state-prediction-p12-h09**: Implements glyph-specific transition logic with neighbor tables for g2 (when clicked on 0, flip up and right neighbors)
- **state-prediction-p12-h06**: Demonstrates neighbor update patterns for g2 (conflicting rule, but h09's evidence is more specific to this case)

## Execution Checklist
1. Confirm the clicked cell (D) has glyph g2 and pre-click value 0
2. Apply [reuse skill: cell-value-flip] to toggle D's value from 0 → 1
3. For glyph g2 with pre-click value 0:
   - Flip the up neighbor (A) from 0 → 1
   - Flip the right neighbor (E) from 0 → 1
4. Leave all other cells unchanged
5. Combine results into final board string: 1 0 1 1 1 1 0 1 0 → **101111010**

## Cautions
- Requires explicit transition rules for each glyph-state combination
- Assumes no chained reactions
- Depends on accurate neighbor_table lookup
- Conflicting rules between retrieved skills may require prioritization based on evidence (h09's step 3 supports up/right flip for g2 on 0)

Current observations and environment feedback always override this skill.