# Predict Queue After K2 Press (SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when the two blue (B) cards are in a SPLIT configuration (one in positions 1–3, one in 4–6).

## Possible Strategies
1. Identify the positions of both blue cards in the current queue.
2. Confirm the SPLIT configuration (one card in left half, one in right half).
3. Apply the K2-specific rule for SPLIT: swap the positions of the two blue cards.
4. Update the queue with the swapped blue cards, leaving other cards unchanged.

## Retrieved Lessons
- From **state-prediction-q01-h13**: When K2 is pressed and B cards are in SPLIT, the two B cards are swapped (e.g., B56 and B16 swapped between positions 2 and 6).
- From **state-prediction-q01-h08**: K2 with SPLIT configuration swaps the two blue cards between their positions.
- From **color-based-card-rearrangement**: The same key and configuration (K2 + SPLIT) must always apply the same rule (swap B cards).

## Execution Checklist
1. **Identify B cards**: Locate the two blue cards in the queue (e.g., B48 and B45).
2. **Validate SPLIT**: Confirm one B is in positions 1–3 (B48 at position 3) and the other in 4–6 (B45 at position 6).
3. **Apply K2-SPLIT rule**: Swap the positions of the two B cards.
4. **Compute new queue**: Replace the original B positions with swapped values, leaving other cards unchanged.

## Cautions
- Ensure the configuration is strictly SPLIT (not BOTH_LEFT or BOTH_RIGHT) before applying the swap rule.
- The rule applies only to K2 and B cards; other keys/colors have different rules.
- No direct executable actions are available (action_space is empty), so this is a prediction-only skill.

Current observations and environment feedback always override this skill.