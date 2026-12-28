# Key-Driven Queue Rearrangement for K2 (Green) - BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with the BOTH_RIGHT case, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify the Green cards in the current queue.
2. Confirm they are in the RIGHT_HALF (positions 4-6).
3. Apply the BOTH_RIGHT rule: move Green cards to the LEFT_HALF (positions 1-3) and swap with LEFT_HALF cards.
4. Predict the resulting queue state.

## Retrieved Lessons
- **K2 (Green) - BOTH_RIGHT**: When both Green cards are in the right half, they are moved to the left half, swapping with the left half cards (as per state-prediction-q11-h20 and state-prediction-q11-h06).
- **Queue rearrangement**: The left half cards are moved to the right half, and Green cards occupy the left half positions.

## Execution Checklist
- **Identify Green cards**: Locate both Green cards in the current queue. In the initial queue: G50 (position 4), G52 (position 6).
- **Confirm case**: Both Green cards are in positions 4-6 → BOTH_RIGHT.
- **Apply rule**: Move Green cards to the left half (positions 1-3) and swap with the left half cards (B93, B44, R64).
- **Predict new queue**: 
  - Left half (positions 1-3): G50, G52, R64
  - Right half (positions 4-6): B93, B44, R65

## Cautions
- Assumes consistent rule application across key presses; may require adjustments if environmental feedback contradicts expected outcomes.
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps (e.g., K2 action) demonstrate consistent rearrangement patterns.

Current observations and environment feedback always override this skill.