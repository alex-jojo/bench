# Predict K2 Rearrangement (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) in a BOTH_RIGHT case, where both G cards are in positions 4–6.

## Possible Strategies
1. Confirm G cards are in positions 4–6 (BOTH_RIGHT case)
2. Apply K2's rearrangement rule for BOTH_RIGHT: move left G card to position 1, right G card to position 5
3. Generate next_state by reordering source positions

## Retrieved Lessons
- **K2 (G) - BOTH_RIGHT**: Pressing K2 moves the left G card to position 1 and the right G card to position 5 (validated in state-prediction-q04-h01)
- **Queue Reordering**: Cards outside the G cards shift to accommodate the rearrangement (as seen in state-prediction-q04-h16 examples)

## Execution Checklist
1. **Verify Case**: Confirm both G cards are in positions 4–6:
   - Current queue: [B85, R37, B13, R94, G63, G62]
   - G cards at positions 5 (G63) and 6 (G62) → BOTH_RIGHT case
2. **Apply Rule**:
   - Move left G (position 5) to position 1
   - Move right G (position 6) to position 5
   - Shift other cards to fill gaps
3. **Generate Next State**:
   - Position 1: G63 (from position 5)
   - Position 2: B85 (from position 1)
   - Position 3: R37 (from position 2)
   - Position 4: B13 (from position 3)
   - Position 5: G62 (from position 6)
   - Position 6: R94 (from position 4)

## Cautions
- Assumes valid BOTH_RIGHT case parameters (both G cards in positions 4–6)
- Requires action budget to execute the press
- No evidence for K2 behavior in SPLIT or BOTH_LEFT cases
Current observations and environment feedback always override this skill.