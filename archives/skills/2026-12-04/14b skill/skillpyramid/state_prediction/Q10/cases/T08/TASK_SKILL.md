# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue rearrangement after pressing a key (K1, K2, K3) based on color-specific spatial configurations.

## Possible Strategies
1. Identify the inspection color based on the pressed key (K1: G, K2: B, K3: R)
2. Locate both cards of the inspection color in the queue
3. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
4. Apply the configuration-specific rearrangement rule for the key-color pair
5. Calculate the new queue state based on observed patterns from trajectory H04 and H05

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Key presses trigger specific rearrangements based on color card configurations. Same key and configuration produce consistent results.
- **state-prediction-q10-h04**: For K1 (G) in SPLIT configuration, the left G card moves to the front (position 1).
- **state-prediction-q10-h05**: When G cards are in BOTH_RIGHT configuration, they shift left and the card from position 4 moves to the end.

## Execution Checklist
1. **Identify inspection color**: K1 → G
2. **Locate G cards**: G42 (position 2), G81 (position 4)
3. **Determine configuration**: SPLIT (one in left half, one in right half)
4. **Apply rule for K1/SPLIT**: Move left G card (G42) to front
5. **Calculate new queue**: 
   - Original: [R75, G42, R80, G81, B51, B97]
   - After moving G42 to position 1: [G42, R75, R80, G81, B51, B97]

## Cautions
- Rules for SPLIT configurations are less well-documented than BOTH_LEFT/BOTH_RIGHT cases
- No evidence exists for K1 behavior when G cards are in BOTH_RIGHT configuration
- Always verify against current observation if multiple rules could apply
- The same key-case combination may have different rules across trajectories

Current observations and environment feedback always override this skill.