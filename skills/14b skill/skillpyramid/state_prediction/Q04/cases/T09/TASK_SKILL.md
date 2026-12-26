# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-queue rearrangement based on key-inspected color (R/G/B) and branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT) to determine specific rearrangement rules.

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1: R, K2: G, K3: B)
2. Determine the branch by checking the positions of the two cards of the inspected color
3. Apply the branch-specific permutation defined for the key and branch
4. Update the queue according to the permutation rule

## Retrieved Lessons
- **key-color-branch-rearrangement-pattern**: Provides abstract pattern for permutations based on key-inspected color and branch conditions
- **state-prediction-q04-h14**: For Q04 instance, K3/BOTH_RIGHT swaps first two elements of left half (positions 1-3) with first two of right half (positions 4-6), then moves third element of right half to end
- **state-prediction-q04-h20**: For Q04 instance, K3/BOTH_LEFT swaps positions 1 ↔ 3, K3/BOTH_RIGHT swaps positions 3 ↔ 4 and 5 ↔ 6

## Execution Checklist
1. **Locate both cards of the inspected color (B for K3)**
   - Current queue: R17 G84 G21 B80 B31 R93
   - Blue cards at positions 4 (B80) and 5 (B31)

2. **Determine branch (BOTH_RIGHT)**
   - Both blue cards in positions 4-6 → BOTH_RIGHT

3. **Apply K3/BOTH_RIGHT rule from state-prediction-q04-h14**
   - Swap first two elements of left half (positions 1-3: R17, G84) with first two of right half (positions 4-6: B80, B31)
   - Resulting left half: B80, B31, G21
   - Right half becomes: R17, G84, R93
   - Move third element of right half (R93) to end

4. **Final queue state**
   - B80, B31, G21, R17, G84, R93

## Cautions
- Rules are instance-specific (Q04) and may not generalize to other instances
- Conflicting rules exist for K3/BOTH_RIGHT (state-prediction-q04-h14 vs. state-prediction-q04-h20), prioritize tested rules for Q04
- Avoid assumptions for unobserved branches (e.g., K3/BOTH_LEFT)

Current observations and environment feedback always override this skill.