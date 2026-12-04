# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing an inspection key (K1/K2/K3) based on the color-specific rearrangement rules for the detected position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the two cards of the inspection color (R for K1)
2. Determine their position case (SPLIT in this instance)
3. Apply the K1-specific rearrangement rule for SPLIT cases
4. Compute the resulting queue configuration

## Retrieved Lessons
- "swap-cards-across-halves-based-on-color-position" provides the core mechanism for color-based repositioning
- "state-prediction-q09-h09" shows that when K1 is pressed with R cards in SPLIT configuration, the R cards move to positions 3 and 5 (as observed in trajectory H09)
- "state-prediction-q09-h13" confirms that pressing K1 with R cards in the right half (BOTH_RIGHT) causes a rotation of the first three cards to the end

## Execution Checklist
1. Locate both R cards in the queue: R96 (position 1) and R66 (position 4)
2. Confirm SPLIT case (one card in left half, one in right half)
3. Apply K1-specific SPLIT rule: move R cards to positions 3 and 5
4. Shift other cards accordingly to maintain queue length

## Cautions
- The exact rearrangement pattern for K1/SPLIT is inferred from trajectory H09 examples
- No explicit rules are provided for untested K1/SPLIT scenarios
- Ensure the queue maintains six distinct cards after transformation

Current observations and environment feedback always override this skill.