# Key-Press State Prediction for Card Queue Permutation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the card queue state after pressing a key (K1, K2, K3) based on the inspected color and branch condition (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1: R, K2: G, K3: B)
2. Locate both cards of the inspected color in the current queue
3. Determine the branch type (BOTH_LEFT, SPLIT, BOTH_RIGHT) based on their positions
4. Apply the key-specific rearrangement rule for the identified branch
5. Compute the new queue state using the rule

## Retrieved Lessons
- From `key-color-branch-rearrangement-pattern`: The permutation logic depends on the key, inspected color, and branch type. Rules must be applied based on the specific combination.
- From `state-prediction-q04-h14`: For K1 (R) in BOTH_LEFT branch, the rule is to move the first element of the right half (positions 4–6) to the end of the queue.

## Execution Checklist
1. **Identify inspected color** based on the key pressed (K1: R, K2: G, K3: B)
2. **Locate both cards** of the inspected color in the current queue
3. **Determine branch type**:
   - BOTH_LEFT: Both cards in positions 1–3
   - BOTH_RIGHT: Both cards in positions 4–6
   - SPLIT: One card in positions 1–3, one in positions 4–6
4. **Apply rule for K1/BOTH_LEFT**:
   - Move the first element of the right half (positions 4–6) to the end of the queue
5. **Construct new queue** by applying the rule to the original positions

## Cautions
- This skill assumes the rule for K1/BOTH_LEFT is consistent with the observed behavior in `state-prediction-q04-h14`
- No rules are defined for unobserved key-branch combinations (e.g., K1/BOTH_RIGHT, K3/BOTH_LEFT)
- The rule table must be consulted for exact permutations, and this skill only implements known patterns

Current observations and environment feedback always override this skill.