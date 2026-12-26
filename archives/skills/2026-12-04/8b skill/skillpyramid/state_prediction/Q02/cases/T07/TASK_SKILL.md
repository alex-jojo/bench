# Predict K1 Split Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when the color case is SPLIT, using color-based rearrangement rules.

## Possible Strategies
1. Identify the positions of both B cards in the current queue.
2. Apply the split case transformation rule for K1 (B), moving the right B card to the left half.
3. Validate the resulting position case to ensure consistency with the split configuration.

## Retrieved Lessons
- **color-based-card-rearrangement-rule**: Generalized rule for rearranging cards based on color and position, applicable across all key presses and configurations.
- **state-prediction-q02-h09**: When K1 (B) is pressed in a SPLIT case, the right B card is moved to the left half.
- **state-prediction-q02-h04**: For K1 (B) in SPLIT, the left B card is moved to the right half. However, this conflicts with h09, so the rule from h09 is prioritized due to direct relevance.

## Execution Checklist
1. **Identify Target Color**: Confirm K1 is assigned to B.
2. **Assess Position Distribution**: Check if B cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT. Current queue: B3 (position 3) and B59 (position 6) → SPLIT.
3. **Apply Rearrangement Logic**: 
   - Move the right B card (B59 at position 6) to the left half (positions 1–3).
   - This results in B59 moving to position 3, pushing the existing B3 (position 3) to position 4.
4. **Execute Action**: Perform the rearrangement while preserving the same key-case rule (K1 in SPLIT always moves the right B card to the left half).

## Cautions
- Assumes consistent rearrangement rules for the same key and case pair (K1 in SPLIT).
- Requires valid split case verification to ensure the movement aligns with observed patterns.
- Conflicting rules from different skills (e.g., h04 vs. h09) are resolved by prioritizing the most directly relevant rule (h09).

Current observations and environment feedback always override this skill.