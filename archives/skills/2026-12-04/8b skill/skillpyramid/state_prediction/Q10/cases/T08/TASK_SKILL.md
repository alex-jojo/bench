# Predict Split Color Queue State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Green) with a SPLIT position case, applying the shared split case rearrangement rule.

## Possible Strategies
1. Confirm G card positions (positions 2 and 4) match SPLIT case definition.
2. Execute split case transformation using K1/G color-key mapping.
3. Validate resulting queue configuration against expected position rules.

## Retrieved Lessons
- **position-based-card-rearrangement**: Apply SPLIT case rule (move left card to right half).
- **state-prediction-q10-h19**: K1 (G) in SPLIT case moves left card to right half.
- **state-prediction-q10-h20**: Use color-key mapping to trigger position-based rearrangement.

## Execution Checklist
1. **Identify target color**: K1 → Green (G).
2. **Locate G cards**: 
   - G42 at position 2 (left half)
   - G81 at position 4 (right half)
3. **Determine position case**: SPLIT (one card in each half).
4. **Apply split rule**: Move left card (G42 at position 2) to right half.
5. **Update queue**:
   - G42 moves to position 5 (right half).
   - G81 remains at position 4.
   - Other cards retain original positions.

## Cautions
- Ensure consistent rule application for same key-case pairs.
- Verify action budget constraints (1 action remaining).
- The split rule assumes the left card moves to the right half without displacing existing cards.