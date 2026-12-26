# Card Queue State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color's cards.

## Possible Strategies
1. Identify the inspected color from the key (K1 → B, K2 → R, K3 → G).
2. Locate both cards of the inspected color in the queue.
3. Determine their spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).
4. Apply the key-specific rearrangement rule for the identified case.
5. Compute the new queue state based on the rule.

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: Provides the core logic for color-specific conditional rearrangements. The same key-case combination consistently applies the same rule.
- **state-prediction-q05-h06**: Confirms that for **K1 (B) - SPLIT**, the left blue card moves to the front (position 1) and the right blue card moves to position 4.

## Execution Checklist
1. **Identify inspected color**: From `inspection_colors`, K1 inspects color B.
2. **Locate B cards**: In the current queue `[R17, B21, R3, G26, B51, G40]`, B cards are at positions 2 (B21) and 5 (B51).
3. **Determine distribution**: Position 2 is in the left half (positions 1–3), position 5 is in the right half (positions 4–6). Distribution is **SPLIT**.
4. **Apply rule for K1 (B) - SPLIT**: 
   - Move left B card (B21 at position 2) to front (position 1).
   - Move right B card (B51 at position 5) to position 4.
5. **Compute new queue**:
   - Original: `[R17, B21, R3, G26, B51, G40]`
   - After move: `[B21, R17, R3, B51, G26, G40]`

## Cautions
- Ensure the same key-case combination consistently applies the same rearrangement rule (e.g., K1-SPLIT always moves left B to front and right B to position 4).
- Verify spatial distribution calculations against the exact queue positions.
- Avoid assuming rearrangement rules beyond those explicitly defined by the key-case pairs (e.g., no evidence for K1-BOTH_LEFT or K1-BOTH_RIGHT in this instance).

Current observations and environment feedback always override this skill.