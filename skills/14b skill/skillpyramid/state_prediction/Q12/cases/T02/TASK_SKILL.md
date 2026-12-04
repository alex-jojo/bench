# Color-Press State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the key's assigned color cards.

## Possible Strategies
1. Identify the two cards of the key's assigned color (B for K1)
2. Classify their position case (SPLIT in this instance)
3. Apply the configuration-specific rule for K1-B (from instance-specific patterns)

## Retrieved Lessons
- From `state-prediction-q12-h16`: When K1 (B) is pressed with SPLIT configuration, the first card of the left half (position 1) swaps with the first card of the right half (position 4)
- From `color-configuration-based-queue-rearrangement-framework`: Configuration-specific rules must be applied based on the exact position case

## Execution Checklist
1. Confirm the target color for K1 is B
2. Locate both B cards in the queue (B71 at position 2, B50 at position 6)
3. Verify the position case is SPLIT (one B in left half, one in right half)
4. Apply the SPLIT rule for K1-B: Swap position 1 (G26) with position 4 (R28)
5. Resulting queue: [R28, B71, G9, G26, R25, B50]

## Cautions
- This prediction assumes the rule from `state-prediction-q12-h16` applies to this exact configuration
- Unresolved cases (like K1-BOTH_LEFT) should not be assumed without evidence
- Always verify against current observations if the environment feedback contradicts predictions

Current observations and environment feedback always override this skill.