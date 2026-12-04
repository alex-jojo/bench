# Predict Queue After Color Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a color-specific key (K1, K2, or K3) based on the inspection color's distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) and predefined rearrangement rules.

## Possible Strategies
Apply color-specific swap rules using a shared repositioning mechanism based on initial card positions and inspection key. For K1 (R) with BOTH_LEFT, move the first three cards to the end of the queue, as observed in similar cases where the inspection color's cards were in the right half.

## Retrieved Lessons
- "swap-cards-across-halves-based-on-color-position" provides the core mechanism for card repositioning
- "state-prediction-q09-h13" demonstrates that pressing K1 with the inspection color's cards in the right half moves the first three cards to the end
- "state-prediction-q09-h09" indicates that the same key and position case use consistent rearrangement rules

## Execution Checklist
1. Confirm the inspection color (K1 = R) and position case (BOTH_LEFT)
2. Locate both red cards in the queue: R82 (pos 1) and R51 (pos 3)
3. Apply the rule for K1 with BOTH_LEFT: move the first three cards to the end
4. Generate the predicted queue: [B24, G46, G60, R82, B56, R51]

## Cautions
- Rearrangement rules may vary between instances even with the same position case
- Must account for exact card positions within halves
- Initial observation must be accurately parsed for card positions

Current observations and environment feedback always override this skill.