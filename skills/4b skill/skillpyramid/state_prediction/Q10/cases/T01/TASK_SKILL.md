# Color-Position Branching Key Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized pattern for handling key presses (K1-G, K2-B, K3-R) by determining card rearrangements based on color-specific positional branching (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the key and color: K2 (B) is the active key, inspecting blue cards.
2. Locate both B cards in the queue: B44 (position 1) and B12 (position 2), both in the left half (BOTH_LEFT).
3. Apply the rule for K2 in BOTH_LEFT: Move the two B cards to the front (positions 1 and 2). Since they are already in the front, no change occurs.
4. Generate next_state by reordering cards per rule: The queue remains unchanged.

## Retrieved Lessons
- **color-position-branching-key-rearrangement**: Color-based positional branching logic for K1 (G), K2 (B), and K3 (R).
- **state-prediction-q10-h05**: K2 (B) in BOTH_LEFT requires moving blue cards to the front. Since they are already in the front, the queue remains unchanged.
- **state-prediction-q10-h18**: K2 (B) in BOTH_RIGHT results in no change, aligning with the rule for BOTH_LEFT when cards are already in the correct position.

## Execution Checklist
- **State Check**: Confirm both B cards are in positions 1–3 (BOTH_LEFT).
- **Action**: Apply the rule for K2 in BOTH_LEFT. Since cards are already in the front, no rearrangement is needed.
- **Output**: The queue remains as [B44, B12, R43, G18, G34, R94].

## Cautions
- Assumes consistent rule application for same key/case pairs.
- Does not account for dynamic state changes beyond the defined rule.
- If the rule for K2 in BOTH_LEFT is unclear, verify against trajectory evidence (e.g., state-prediction-q10-h05).