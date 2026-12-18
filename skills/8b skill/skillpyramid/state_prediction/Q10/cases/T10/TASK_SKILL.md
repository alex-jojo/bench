# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (R) with a BOTH_LEFT position case, applying key-specific rearrangement rules.

## Possible Strategies
1. Verify K3's color (R) position case is BOTH_LEFT.
2. Identify source positions of both R cards in first three slots.
3. Apply fixed rearrangement rule for K3/BOTH_LEFT case.
4. Generate next_state by reordering queue according to rule.

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: For K3 (R) in BOTH_LEFT case, move left R to position 6 and right R to position 2.
- **state-prediction-q10-h11**: Confirms K3/R uses shared position-case detection logic with defined rearrangement rules.
- **state-prediction-q10-h07**: Ensures key-specific rules are applied consistently for K3/BOTH_LEFT.

## Execution Checklist
1. **Verify Position Case**: Confirm both R cards (R30, R17) are in positions 1-3 (current queue: [G57, R30, R17, B53, G67, B77]).
2. **Identify Source Positions**: Left R (R30 at position 2), Right R (R17 at position 3).
3. **Apply Rule**: 
   - Move left R (R30) to position 6.
   - Move right R (R17) to position 2.
4. **Generate next_state**: 
   - Position 1: G57 (unchanged)
   - Position 2: R17 (from position 3)
   - Position 3: B53 (unchanged)
   - Position 4: G67 (unchanged)
   - Position 5: B77 (unchanged)
   - Position 6: R30 (from position 2)
   - Final queue: [G57, R17, B53, G67, B77, R30]

## Cautions
- Assumes consistent rearrangement rules for K3/BOTH_LEFT case.
- Requires accurate position case detection; invalid cases may require additional observations.
- The same key and case always use the same rule within an instance.

Current observations and environment feedback always override this skill.