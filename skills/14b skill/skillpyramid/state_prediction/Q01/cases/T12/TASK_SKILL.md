# Color-Key Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) based on the color-specific rearrangement rules and the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards.

## Possible Strategies
1. Identify the target color based on the pressed key (K1 → R, K2 → B, K3 → G).
2. Locate both cards of the target color in the current queue.
3. Determine their spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT).
4. Apply the key-specific rearrangement rule for that configuration.
5. Update the queue state accordingly.

## Retrieved Lessons
- **color-based-card-rearrangement**: Key presses trigger deterministic rearrangements based on color-specific spatial configurations. The same key and configuration must always apply the same rule.
- **state-prediction-q01-h13**: For K1 (R) with BOTH_RIGHT, swap the two R cards and move the rightmost R to the end. Example: R41 and R37 in positions 4-5 → R37 in position 4, R41 in position 6.
- **state-prediction-q01-h17**: K1 (R) with SPLIT swaps the first two positions of the queue. However, this case is not relevant here as the configuration is BOTH_RIGHT.

## Execution Checklist
1. **Identify target color**: K1 → R.
2. **Locate R cards**: Current queue has R74 (position 4) and R57 (position 5).
3. **Determine configuration**: Both R cards are in positions 4-6 → BOTH_RIGHT.
4. **Apply rule**: Swap R74 and R57, then move the rightmost R (originally in position 5) to the end of the queue.
5. **Update queue**: 
   - After swap: positions 4 = R57, 5 = R74.
   - Move R74 (now in position 5) to position 6. Position 5 becomes G15 (original position 6).

## Cautions
- Rules are instance-specific and must be applied based on observed patterns.
- Unobserved configurations (e.g., K1 with BOTH_LEFT) require further testing.
- The same key and configuration must always apply the same rule (e.g., K1 with BOTH_RIGHT always swaps and moves the rightmost R).

Current observations and environment feedback always override this skill.