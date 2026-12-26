# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) by applying key-specific permutation rules based on the branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color.

## Possible Strategies
1. **Inspect the color** assigned to the key (K1: G, K2: R, K3: B).
2. **Identify the positions** of both cards of that color in the queue.
3. **Classify the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on their positions.
4. **Apply the key-specific permutation rule** for that branch.
5. **Compute the new queue state** based on the rule.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Provides branch classification based on the positions of the two cards of the inspected color.
- **state-prediction-q03-h11**: Applies key-specific permutation rules after branch determination. For K3 (B) with branch BOTH_LEFT, the rule may involve moving the blue card in position 3 to position 5 (as observed in state-prediction-q03-h17).

## Execution Checklist
1. Confirm the key pressed (K3) and its associated inspected color (B).
2. Identify the positions of both blue cards in the current queue:
   - B99 at position 1
   - B45 at position 3
3. Classify the branch as **BOTH_LEFT** since both blue cards are in positions 1–3.
4. Apply the permutation rule for **K3 (B) with branch BOTH_LEFT**:
   - Move the blue card in position 3 (B45) to position 5.
   - Shift the card originally at position 5 (R51) to position 3.
5. Compute the new queue state:
   - Positions 1: B99
   - Positions 2: R40
   - Positions 3: R51
   - Positions 4: G25
   - Positions 5: B45
   - Positions 6: G5

## Cautions
- This skill assumes the branch classification is accurate and that the permutation rule for K3 (B) with BOTH_LEFT is to move the blue card in position 3 to position 5 (as per state-prediction-q03-h17).
- If the environment's rule table differs, the prediction may be incorrect.
- The permutation rules are derived from limited observations and may not cover all edge cases.

Current observations and environment feedback always override this skill.