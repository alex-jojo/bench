# Color-Queue Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the key's assigned color cards.

## Possible Strategies
1. Identify target color cards for the pressed key (K3 → R)
2. Classify their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. Apply configuration-specific rearrangement rules for K3-R:
   - **BOTH_LEFT**: Swap R cards and shift adjacent cards (based on state-prediction-q12-h16 and h19)
   - **BOTH_RIGHT**: Unresolved, but avoid assumptions
   - **SPLIT**: Unresolved, but avoid assumptions

## Retrieved Lessons
- From `color-configuration-based-queue-rearrangement-framework`: Use configuration-specific rules for key-color pairs.
- From `state-prediction-q12-h16`: When K3 (R) is pressed with BOTH_LEFT (R cards in positions 1–3), the R cards are swapped and adjacent cards shift.
- From `state-prediction-q12-h19`: For K3 (R) - BOTH_LEFT, the left half (positions 1–3) is rotated right once, moving the last card to the front.

## Execution Checklist
1. **Identify R Cards**: Locate both R cards in the current queue (R16 at position 2, R17 at position 3).
2. **Classify Configuration**: Both R cards are in positions 1–3 → **BOTH_LEFT**.
3. **Apply Rule**: Based on `state-prediction-q12-h16` and `h19`, rotate the left half (positions 1–3) right once:
   - Original left half: [G78, R16, R17]
   - After rotation: [R17, G78, R16]
4. **Construct New Queue**: Replace the left half with the rotated values:
   - Resulting queue: [R17, G78, R16, B25, G73, B88]

## Cautions
- Rules for K3-R in BOTH_RIGHT or SPLIT configurations are untested and should not be assumed.
- Always verify the exact behavior of the key press using environment feedback if available.
- Avoid generalizing beyond the observed cases for each key-color pair.

Current observations and environment feedback always override this skill.