# Card Queue Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) based on the inspected color's spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1 → B, K2 → R, K3 → G).
2. Locate both cards of the inspected color in the current queue.
3. Determine their spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).
4. Apply the key-specific rearrangement rule for the detected case.
5. Compute the new queue configuration.

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: General framework for handling color-specific spatial distribution rules.
- **state-prediction-q05-h06**: Confirmed that pressing K2 (R) in the BOTH_RIGHT case swaps positions 2 and 4.
- **state-prediction-q05-h05**: Additional validation of K2 (R) behavior in different cases, though only the BOTH_RIGHT rule is directly applicable here.

## Execution Checklist
1. **Identify inspected color**: For K2, the inspected color is R.
2. **Locate R cards**: In the current queue `[G9, B76, B12, R19, G87, R38]`, the red cards are R19 (position 4) and R38 (position 6).
3. **Determine distribution**: Both R cards are in positions 4–6 → **BOTH_RIGHT**.
4. **Apply rule**: From state-prediction-q05-h06, pressing K2 in the BOTH_RIGHT case swaps positions 2 and 4.
   - Before: `[G9, B76, B12, R19, G87, R38]`
   - After swapping positions 2 (B76) and 4 (R19): `[G9, R19, B12, B76, G87, R38]`

## Cautions
- This solution assumes the rule from state-prediction-q05-h06 applies universally to K2 (R) in the BOTH_RIGHT case.
- If multiple rules exist for the same key-case combination, prioritize the one with the most direct evidence (e.g., h06 over h05 or h08).
- Avoid applying rules for untested cases (e.g., K2 with split red cards) unless forced by the queue state.

Current observations and environment feedback always override this skill.