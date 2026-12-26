# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue rearrangement after pressing a key (K1, K2, K3) based on the inspected color's spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspection color for the pressed key (K1: G, K2: B, K3: R)
2. Locate both cards of that color in the current queue
3. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
4. Apply the key-specific rearrangement rule for that configuration
5. Compute the new queue state by applying the rule

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Provides framework for key-based state transitions, emphasizing that the same key and configuration always use the same rearrangement rule.
- **state-prediction-q10-h04**: Confirms that for K3 (R) in SPLIT configuration, pressing the key swaps the two R cards with positions 4 and 5 (e.g., R cards at positions 3 and 4 → positions 4 and 5).
- **state-prediction-q10-h06**: Shows that for K3 (R) in SPLIT configuration, the right R card (position 5) moves to front (position 1), and the left R card (position 2) moves to position 3.

## Execution Checklist
1. **Identify inspection color**: For K3, the inspected color is R (red).
2. **Locate both R cards**: In current queue [B15, R82, B80, G85, R7, G27], R cards are at positions 2 (R82) and 5 (R7).
3. **Determine configuration**: One R in left half (positions 1-3), one in right half (positions 4-6) → SPLIT.
4. **Apply K3 rule for SPLIT**: Based on h06's example, move the right R (position 5) to front (position 1), and the left R (position 2) to position 3.
5. **Compute new queue**:
   - Original: [B15, R82, B80, G85, R7, G27]
   - After K3 press: [R7, B15, R82, B80, G85, G27]

## Cautions
- Rules may vary between trajectories; this prediction is based on observed patterns in h04 and h06.
- The SPLIT configuration for K3 (R) may have edge cases not covered by the current evidence.
- Always verify against environment feedback, as this skill relies on provisional rules from limited observations.

Current observations and environment feedback always override this skill.