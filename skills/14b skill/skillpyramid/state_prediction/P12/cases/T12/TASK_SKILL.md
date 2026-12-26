# Predict State After Clicking g2 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell (button E) with a pre-click value of 0, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and pre-click value (0)
2. Apply atomic cell-value-flip to toggle the clicked cell (E)
3. Apply glyph-specific neighbor updates based on original state:
   - For g2 on 0: flip up and right neighbors (B and F)
   - Use original board state for all neighbor updates
   - Clip changes at board boundaries

## Retrieved Lessons
- **cell-value-flip**: Provides atomic toggle operation for clicked cell
- **state-prediction-p12-h09**: Contains glyph-specific transition rules for g2 on 0 (flip up and right neighbors)
- **state-prediction-p12-h06**: Confirms neighbor updates depend on original pre-click state

## Execution Checklist
1. Confirm clicked cell is E (row 2, column 2) with glyph g2
2. Verify pre-click value is 0 (from "before" state: 111101110)
3. Apply cell-value-flip to toggle E from 0 → 1
4. Identify up neighbor (B) and right neighbor (F)
5. Flip up neighbor (B) from original 1 → 0
6. Flip right neighbor (F) from original 1 → 0
7. Leave all other cells unchanged (A, C, D, G, H, I)
8. Compose final state: 1 0 1 1 1 0 1 1 0

## Cautions
- Only apply neighbor updates based on original pre-click state
- No chained transitions or recursive clicks
- Ensure boundary clipping (no out-of-bounds neighbor updates)
- Conflicting rules in retrieved skills suggest verifying with multiple sources

Current observations and environment feedback always override this skill.