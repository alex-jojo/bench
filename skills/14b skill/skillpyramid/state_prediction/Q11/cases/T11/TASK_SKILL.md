# Queue Permutation After K3 Press (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when inspecting blue cards (B) in the BOTH_LEFT position case (both blue cards in positions 1-3).

## Possible Strategies
1. Identify blue cards in the current queue
2. Confirm they are in positions 1-3 (BOTH_LEFT case)
3. Apply the K3/BOTH_LEFT permutation rule: swap positions 1 and 4

## Retrieved Lessons
- From *state-prediction-q11-h16*: When K3 is pressed with both blue cards in positions 1-3, positions 1 and 4 are swapped. This was observed in multiple trajectories with consistent results.
- From *q11-key-branch-permutation-logic*: The permutation rule depends on the key (K3) and branch (BOTH_LEFT), and must be applied to the current queue state.

## Execution Checklist
1. Confirm blue cards are in positions 1-3:
   - Current queue: [B21, R55, B71, G74, G94, R82]
   - Blue cards at positions 1 and 3 → BOTH_LEFT case confirmed
2. Apply K3/BOTH_LEFT rule:
   - Swap positions 1 (B21) and 4 (G74)
3. Resulting queue: [G74, R55, B71, B21, G94, R82]

## Cautions
- This rule applies only when blue cards are in positions 1-3 (BOTH_LEFT). If they were in different positions, a different rule would apply.
- No evidence exists for K3/BOTH_LEFT in other trajectories, but the observed pattern in h16 is consistent.

Current observations and environment feedback always override this skill.