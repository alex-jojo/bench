# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue-state-prediction for tasks involving key presses that inspect specific colors (R/G/B) and require conditional permutations based on the spatial distribution of the inspected color's cards.

## Possible Strategies
1. Identify the key's inspection color (K1: R, K2: G, K3: B)
2. Locate both cards of that color in the queue
3. Determine their position branch (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the predefined rearrangement rule for [key][branch] pair
5. Compute the new queue state based on the rule

## Retrieved Lessons
- **key-color-branch-rearrangement-pattern**: Provides the foundational logic for mapping key-branch pairs to queue permutations
- **state-prediction-q04-h14**: Demonstrates application of position branch analysis for K1/R
  - When K1 is pressed and red cards are in BOTH_LEFT, move the first element of the right half (positions 4-6) to the end

## Execution Checklist
1. **Identify inspection color** for K1 (R)
2. **Locate both R cards** in current queue: R41 (pos1), R73 (pos2)
3. **Determine branch**: BOTH_LEFT (both in positions 1-3)
4. **Apply rule**: Move first element of right half (pos4: B69) to end
5. **Compute new queue**: [R41, R73, B78, G74, G8, B69]

## Cautions
- Requires explicit rule table mapping [action][branch] to permutation orders (not provided in this context)
- Avoid assumptions for untested branches (e.g., K1/BOTH_RIGHT)
- Conflicting rules may exist across different instance skills (e.g., rotation vs. swap)

Current observations and environment feedback always override this skill.