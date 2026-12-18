# Predict K2 Rearrangement for BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with BOTH_LEFT position case for color G by applying position-specific rearrangement rules.

## Possible Strategies
1. Identify the positions of both G cards in the current queue
2. Confirm the BOTH_LEFT case (both cards in positions 1-3)
3. Apply the K2 rearrangement rule for BOTH_LEFT case
4. Generate the next_state queue configuration

## Retrieved Lessons
- For K2 (G) in BOTH_LEFT case: Swap the second G card with position 5 (from state-prediction-q11-h05)
- For K2 (G) in SPLIT case: Move rightmost G to position 4 (from state-prediction-q11-h03)
- For K2 (G) in BOTH_LEFT case: Swap G cards when both are in left half (from state-prediction-q11-h04)

## Execution Checklist
1. **Identify G card positions**: Current queue has G45 (position 2) and G92 (position 3)
2. **Confirm BOTH_LEFT case**: Both G cards are in positions 1-3
3. **Apply rule**: Swap second G card (position 3) with position 5
   - Position 3 (G92) ↔ Position 5 (R30)
4. **Generate next_state**:
   - Position 1: R59
   - Position 2: G45
   - Position 3: R30
   - Position 4: B94
   - Position 5: G92
   - Position 6: B36

## Cautions
- Assumes consistent rule application for K2 in BOTH_LEFT case
- Requires accurate initial position detection
- If the rule appears inconsistent with other observations, re-evaluate the position case classification

Current observations and environment feedback always override this skill.