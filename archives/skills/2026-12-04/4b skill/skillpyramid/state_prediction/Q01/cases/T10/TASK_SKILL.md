# Predict K2 Both Right Queue

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with the BOTH_RIGHT case, applying color-specific rearrangement rules based on card positions.

## Possible Strategies
1. Identify the two cards of color B (assigned to K2).
2. Determine their positional relationship (BOTH_RIGHT) based on their positions in the queue.
3. Apply the rearrangement rule for BOTH_RIGHT: leave the cards unchanged.
4. Execute the press and confirm the queue remains unchanged.

## Retrieved Lessons
- **state-prediction-q01-h08**: For BOTH_RIGHT case, cards are left unchanged.
- **color-specific-position-based-rearrangement-framework**: Apply case-specific rules consistently for the same key and case.
- **state-prediction-q01-h12**: Pressing a key swaps color cards regardless of position, but this conflicts with case-specific rules.

## Execution Checklist
1. **Identify B cards**: Locate the two B cards in the current queue.
   - Current queue: R67 (1), G63 (2), G90 (3), R46 (4), B93 (5), B91 (6).
   - B cards are at positions 5 and 6 (BOTH_RIGHT case).

2. **Determine case**: Both B cards are in positions 4–6 → BOTH_RIGHT.

3. **Apply rule**: For BOTH_RIGHT, leave the B cards unchanged.

4. **Execute press**: Press K2. The queue remains unchanged.

## Cautions
- Assumes consistent case rules (BOTH_RIGHT leaves cards unchanged).
- If the queue changes unexpectedly, recheck positional relationships or case rules.
- Pressing K2 consumes one action budget even if the queue remains unchanged.

Current observations and environment feedback always override this skill.