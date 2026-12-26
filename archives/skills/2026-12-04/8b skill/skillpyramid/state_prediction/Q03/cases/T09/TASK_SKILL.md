# Green-Right Rearrangement Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when green cards are in BOTH_RIGHT configuration, applying color-specific positional rules.

## Possible Strategies
1. Verify green cards are in positions 4-6 (BOTH_RIGHT)
2. Execute K1 press effect based on color position case
3. Predict resulting queue state after rearrangement

## Retrieved Lessons
- **color-driven-positional-rearrangement**: Apply color-specific positional rules for K1 presses when target color is in BOTH_RIGHT configuration
- **state-prediction-q03-h14**: When K1 (G) is pressed with both cards in the right half, move them to the left half while displacing the first card of the left half
- **state-prediction-q03-h15**: For K1 (G) in BOTH_RIGHT, move both cards to the left half with specific positional adjustments

## Execution Checklist
1. **Verify Position Case**: Confirm green cards are in positions 4-6 (BOTH_RIGHT)
   - Current queue: B25 B32 R18 G21 G72 R62 → G cards at positions 4 and 5 ✅
2. **Apply Rearrangement Rule**: 
   - Move left green card (position 4) to position 1
   - Move right green card (position 5) to position 2
   - Displace original position 1 card (B25) to position 6
3. **Predict Resulting Queue**: 
   - New positions: G21 (1), G72 (2), B32 (3), R18 (4), B25 (5), R62 (6)
   - Final queue: G21 G72 B32 R18 B25 R62

## Cautions
- Assumes consistent rearrangement rules for K1 and green cards in BOTH_RIGHT case
- Requires verification of initial position state
- Untested cases may require adjustment based on environment feedback