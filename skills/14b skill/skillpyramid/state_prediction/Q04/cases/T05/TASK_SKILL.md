# Key-Press Queue Prediction for Instance Q04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue permutations in Instance Q04 when pressing keys that inspect specific colors (R/G/B) under defined position cases (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify the two cards of the inspected color (B for K3)
2. Determine their positions to confirm the SPLIT case (one in 1-3, one in 4-6)
3. Apply the K3-SPLIT rule from observed instance data
4. Generate the new queue state based on the rule

## Retrieved Lessons
- From **state-prediction-q04-h14**: When K3 is pressed with B cards in SPLIT positions, the right B card moves to position 6 and swaps with position 4 (e.g., B33 at position 4 moved to 6, R70 at 6 moved to 4)
- From **state-prediction-q04-h20**: K3-SPLIT may leave the queue unchanged in some cases, but this contradicts h14's observed behavior
- From **state-prediction-q04-h08**: K3-SPLIT involves moving the right B card to the end and swapping with the rightmost card in the same half

## Execution Checklist
1. Confirm inspected color for K3 is B (blue)
2. Locate B cards in current queue: B71 (position 1) and B52 (position 6)
3. Verify SPLIT case: one B in front half (1-3), one in back half (4-6)
4. Apply K3-SPLIT rule: 
   - Move right B card (B52 at position 6) to end (no change)
   - Swap position 4 (R71) with position 6 (B52)
5. Resulting queue: [B71, G51, R45, B52, G42, R71]

## Cautions
- Rule for K3-SPLIT may vary between trajectories (h14 shows swap, h20 shows no change)
- Prioritize rules with explicit evidence (h14's swap behavior is more concrete)
- Avoid assumptions for unobserved cases (e.g., K3-BOTH_LEFT)

Current observations and environment feedback always override this skill.