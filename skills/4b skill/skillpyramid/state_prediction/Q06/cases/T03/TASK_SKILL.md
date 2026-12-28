# Predict K2 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K2 with a SPLIT case by applying standardized blue card movement rules.

## Possible Strategies
1. Identify both blue cards in the current queue.
2. Determine their positions (one in first half, one in second half) for SPLIT case.
3. Apply K2's SPLIT rule: move both blue cards one position to the left.
4. Generate the next state by shifting cards accordingly.

## Retrieved Lessons
- **K2 (Blue) SPLIT**: Move both blue cards one position to the left. The card in the second half moves to the first half, and the card in the first half moves to the position before the second half card (state-prediction-q06-h12).
- **Consistency**: Apply same rule for identical key-color-branch combinations (card-rearrangement-based-on-branch).

## Execution Checklist
- Confirm blue cards are in SPLIT positions (one in 1-3, one in 4-6).
- Move blue card in first half (position 2) to position 1.
- Move blue card in second half (position 4) to position 3.
- Shift other cards to maintain order: [B1, G92, B63, G76, R89, R45].

## Cautions
- Environmental feedback may override predicted outcomes.
- Ensure no card is duplicated or removed during rearrangement.
- Validate that the final queue matches expected rules for SPLIT case.

Current observations and environment feedback always override this skill.