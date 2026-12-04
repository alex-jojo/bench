# Color-Queue Prediction for K1 (Split Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement-prediction for a specific instance (Q05) when pressing K1 (blue inspection) with the SPLIT position case.

## Possible Strategies
Identify blue cards in the queue, confirm their positions are split (one in left half, one in right half), and apply the known K1-SPLIT rearrangement rule to swap their positions across the queue halves.

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: Defines the general logic of using key presses (K1, K2, K3) with position cases (BOTH_LEFT, SPLIT, BOTH_RIGHT) to trigger color-specific rearrangement rules.
- **state-prediction-q05-h06**: Confirms that pressing K1 with SPLIT blue cards swaps the right blue card to the front (position 1) and the left blue card to position 4.
- **state-prediction-q05-h10**: Provides additional context on how K1 interacts with blue cards in different position cases (e.g., BOTH_LEFT, BOTH_RIGHT).

## Execution Checklist
1. **Identify blue cards**: Locate both blue cards in the current queue (B64 and B87 in the given example).
2. **Confirm SPLIT case**: Verify one blue card is in positions 1–3 (B64 at position 3) and the other in positions 4–6 (B87 at position 4).
3. **Apply K1-SPLIT rule**: Move the right blue card (B87) to position 1 and the left blue card (B64) to position 4.
4. **Preserve other cards**: Leave non-blue cards in their original positions unless displaced by the rearrangement.

## Cautions
- Rearrangement rules may vary between instances; this skill is specific to the observed behavior in Q05.
- Position case determination must be precise (e.g., SPLIT requires one card in each half).
- Blue card identification must be error-free to avoid incorrect application of rules.

Current observations and environment feedback always override this skill.