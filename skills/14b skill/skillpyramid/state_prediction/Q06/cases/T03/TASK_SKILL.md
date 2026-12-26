# Queue Rearrangement for K2 (Blue) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when blue cards are split between the left and right halves (positions 1-3 and 4-6).

## Possible Strategies
Apply the K2-specific rearrangement rule for SPLIT case: move the left blue card to position 1, and the right blue card to position (original position −1). This rule was derived from trajectory H13 in state-prediction-q06-h13.

## Retrieved Lessons
- **key-color-branch-rearrangement-rules**: Provides schema for conditional permutations based on key, color, and branch state.
- **state-prediction-q06-h13**: Contains specific rules for K2 (B color) in SPLIT case: move left B to position 1, right B to (original position −1).

## Execution Checklist
1. Identify blue card positions in the current queue:
   - Current queue: [G92, B1, G76, B63, R89, R45]
   - Blue cards: B1 (position 2), B63 (position 4)
2. Confirm SPLIT case: one blue in left half (positions 1-3), one in right half (positions 4-6).
3. Apply K2-specific rearrangement for SPLIT:
   - Move left blue (B1) to position 1.
   - Move right blue (B63) to position (4 − 1) = 3.
4. Reconstruct the queue:
   - New positions:
     - 1: B1 (from position 2)
     - 2: G92 (displaced from original position 1)
     - 3: B63 (from position 4)
     - 4: G76 (displaced from original position 3)
     - 5: R89 (unchanged)
     - 6: R45 (unchanged)

## Cautions
- Conflicting rules exist in other skills (e.g., state-prediction-q06-h16), but this skill prioritizes the most specific and well-documented rule from state-prediction-q06-h13.
- Ensure accurate branch classification (SPLIT) before applying the rule.
- Unobserved cases (e.g., different initial positions) may require further validation.

Current observations and environment feedback always override this skill.