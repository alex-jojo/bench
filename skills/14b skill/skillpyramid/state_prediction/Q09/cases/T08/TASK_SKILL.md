# K3 Green Split Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 when green cards are in split positions (one in positions 1–3, one in 4–6).

## Possible Strategies
1. Identify the positions of both green cards in the queue
2. Confirm they are in SPLIT configuration (one in left half, one in right half)
3. Apply the K3 SPLIT rearrangement rule: move left green card to position 4 and right green card to position 6
4. Generate the new queue state based on this rule

## Retrieved Lessons
- **k3-green-split-rearrangement**: Provides atomic rule for K3 green split cases. Moves left green to position 4 and right green to position 6.
- **state-prediction-q09-h04**: Contains instance-specific K3 green split handling with verification steps.
- **state-prediction-q09-h02**: Offers optimization patterns for split position prediction based on observed transformations.

## Execution Checklist
1. **Identify Green Cards**: Locate both green cards in the queue (G13 and G84 in this case)
2. **Verify Split Configuration**: Confirm one green is in positions 1–3 (G13 at position 3) and the other in 4–6 (G84 at position 6)
3. **Apply K3 SPLIT Rule**: 
   - Move left green (G13 at position 3) to position 4
   - Move right green (G84 at position 6) to position 6 (no change)
4. **Adjust Other Cards**: Shift non-green cards to fill vacated positions while maintaining their relative order
5. **Generate New Queue**: Resulting queue is [B73, R94, B22, G13, R84, G84]

## Cautions
- Requires exactly two green cards in the queue
- Only applicable when green cards are in SPLIT configuration
- Assumes consistent rule application across instances
- Does not account for untested configurations (e.g., K3 BOTH_LEFT or BOTH_RIGHT)

Current observations and environment feedback always override this skill.