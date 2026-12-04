# Queue Rearrangement Prediction for Q07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (G) when green cards are in BOTH_RIGHT configuration for instance Q07.

## Possible Strategies
Identify green cards in current queue, determine their spatial configuration (BOTH_RIGHT), apply the key-specific transformation rule for K3 (G) in BOTH_RIGHT case, and compute resulting queue state.

## Retrieved Lessons
- **color-positional-rearrangement**: Provides spatial distribution analysis and case classification (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q07-h03**: Applies key-specific transformation rules for K3 (G) in BOTH_RIGHT case (shift both G cards left by one and move original position 4 card to end).

## Execution Checklist
1. Identify green cards in current queue: G85 (position 4) and G19 (position 6)
2. Confirm spatial configuration is BOTH_RIGHT (both cards in positions 4-6)
3. Apply K3 (G) transformation for BOTH_RIGHT case:
   - Shift both G cards left by one position
   - Move original position 4 card (G85) to end of queue
4. Compute resulting queue state:
   - Original positions: [R41, B97, R29, G85, B98, G19]
   - After transformation: [R41, B97, R29, B98, G19, G85]

## Cautions
- Only applicable when exactly two green cards exist in the queue
- Transformation rules are specific to instance Q07 and may not generalize
- Position case determination must be precise to avoid incorrect rule application

Current observations and environment feedback always override this skill.