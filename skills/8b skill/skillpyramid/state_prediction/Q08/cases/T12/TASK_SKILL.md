# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Green) with a SPLIT case, applying position-based rearrangement rules.

## Possible Strategies
1. Identify positions of both G cards in the current queue.
2. Verify the SPLIT case (one card in first half, one in second half).
3. Apply K1-specific rearrangement rule for SPLIT case: move left G to position 1, right G to position 6.
4. Generate next_state by reordering cards according to the rule.

## Retrieved Lessons
- **card-position-based-rearrangement**: Use position-specific transformation logic for SPLIT case (move left card to position 1, right card to position 6).
- **state-prediction-q08-h01**: K1 (G) SPLIT case rule explicitly defines moving left G to position 1 and right G to position 6.
- **state-prediction-q08-h18**: Overrides shared logic for K1 SPLIT case, confirming left G → position 1, right G → position 6.

## Execution Checklist
- **Current Queue**: B21 B57 G95 R40 G67 R69
- **Target Color**: G (mapped to K1)
- **Position Case**: SPLIT (G95 in first half, G67 in second half)
- **Action**: Press K1
- **Transformation**:
  - Move left G (G95 at position 3) to position 1
  - Move right G (G67 at position 5) to position 6
- **Resulting Queue**: G95 B57 B21 R40 R69 G67

## Cautions
- Ensure accurate identification of G card positions before applying transformations.
- Verify that non-target cards (B, R) are not altered unless explicitly required by rules.
- Confirm that the SPLIT case is correctly classified before applying position-specific rules.
- The queue length must remain 6 cards after transformation.

Current observations and environment feedback always override this skill.