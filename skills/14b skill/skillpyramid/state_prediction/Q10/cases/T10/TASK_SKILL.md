# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on the inspected color's card configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Possible Strategies
1. Identify the inspection color based on the pressed key (K1: G, K2: B, K3: R)
2. Locate both cards of the inspection color in the queue
3. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
4. Apply the key-specific rearrangement rule for that configuration
5. Compute the resulting queue state

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Provides general pattern that key actions trigger specific rearrangements based on color card configurations.
- **state-prediction-q10-h05**: Confirms that for K3 (R) in BOTH_LEFT configuration, the two R cards shift left by one position and the card at position 1 moves to the end.
- **state-prediction-q10-h04**: Shows that K3 (R) in SPLIT configuration swaps the two R cards to positions 4 and 5.

## Execution Checklist
1. Confirm the pressed key and its associated inspection color (K3 → R)
2. Identify both R cards in the queue: R30 (position 2) and R17 (position 3)
3. Verify the position case: Both R cards are in positions 1-3 → BOTH_LEFT
4. Apply the rearrangement rule for K3 + BOTH_LEFT:
   - Move R30 to position 1
   - Move R17 to position 2
   - Move the card at position 1 (G57) to position 6
5. Compute new queue: [R30, R17, B53, G67, B77, G57]

## Cautions
- The rule for K3 + BOTH_LEFT is derived from a single observed case (state-prediction-q10-h05) and may not generalize to all instances.
- No evidence exists for K3 behavior when R cards are in BOTH_RIGHT or SPLIT configurations in this specific instance.
- Always verify against environment feedback, as rules may vary across different trajectories.

Current observations and environment feedback always override this skill.