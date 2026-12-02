# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deterministic state prediction for card queue transformations triggered by key presses (K1, K2, K3) based on color-specific spatial configurations (BOTH_LEFT, SPLIT, BOTH_RIGHT).

## Possible Strategies
1. Identify target color cards for the pressed key (K1 → R)
2. Determine their spatial configuration (BOTH_LEFT for positions 2-3 in this case)
3. Apply the key-specific rearrangement rule for that configuration
4. Compute the new queue state based on observed patterns

## Retrieved Lessons
- **color-based-card-rearrangement**: Establishes the framework for deterministic card manipulation based on key, color, and spatial configuration.
- **state-prediction-q01-h02**: Confirms K1 swaps red cards when both are in the left half (positions 1-3).
- **state-prediction-q01-h06**: Validates that K1 swaps red cards in BOTH_LEFT configuration (positions 2-3 in this case).
- **state-prediction-q01-h13**: Shows consistent application of key-specific rules for different color configurations.

## Execution Checklist
1. Verify current queue: [B52, R1, R94, G57, B96, G7]
2. Confirm inspection color for K1 is R
3. Identify R cards at positions 2 (R1) and 3 (R94) → BOTH_LEFT configuration
4. Apply K1 rule for BOTH_LEFT: Swap the two red cards
5. Resulting queue: [B52, R94, R1, G57, B96, G7]

## Cautions
- Assumes consistent rules across instances (only tested in specific trajectories)
- Requires accurate configuration detection (BOTH_LEFT/BOTH_RIGHT/SPLIT)
- No evidence for K1 rules when red cards are in BOTH_RIGHT configuration
- Does not account for unobserved edge cases or rule variations

Current observations and environment feedback always override this skill.