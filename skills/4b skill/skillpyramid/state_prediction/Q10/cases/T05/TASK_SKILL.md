# Predict K2 Split Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with a SPLIT case, applying the color-specific rearrangement rules for B cards in split positions.

## Possible Strategies
1. Identify the positions of both B cards in the current queue.
2. Determine if they are split (one in left half, one in right half).
3. Apply the SPLIT rule for K2 (B) as defined by the retrieved skills.
4. Generate the next_state based on the rearrangement.

## Retrieved Lessons
- **color-position-branching-key-rearrangement**: Color-based positional branching (BOTH_LEFT, BOTH_RIGHT, SPLIT) determines rearrangement rules for K1, K2, and K3.
- **state-prediction-q10-h05**: For K2 (B) in SPLIT, move the right B card to the left half (position 4).
- **state-prediction-q10-h07**: For split cases, the left B card moves to the front, but this may vary based on specific scenarios.

## Execution Checklist
1. **Identify B cards**: Locate both B cards in the current queue. Current queue: B26 (position 1), G93 (2), R22 (3), G47 (4), R78 (5), B62 (6).
2. **Determine split case**: One B in left half (position 1), one in right half (position 6).
3. **Apply K2 (B) SPLIT rule**: Move the right B (position 6) to the left half (position 4).
4. **Generate next_state**: Rearrange the queue to reflect the new positions.

## Cautions
- Split case requires one B card in left half (1-3) and one in right half (4-6).
- Action costs 1 even if the queue remains unchanged.
- Use the same rearrangement rule for same key/case combination.
- Verify that the predicted queue matches the rules from retrieved skills.

Current observations and environment feedback always override this skill.