# Color-Position Branching Key Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized pattern for handling key presses (K1-G, K2-B, K3-R) by determining card rearrangements based on color-specific positional branching (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. **Identify the key and color**: Determine the active key (K1, K2, or K3) and its associated color (G, B, or R).
2. **Assess positional branch**: Check the positions of the two cards of the inspected color:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half (positions 1–3 and 4–6).
3. **Apply color-specific rule**: Execute the rearrangement rule defined by the key and branch (e.g., swap, move, or reposition cards).
4. **Execute action**: Perform the rearrangement based on the rule, ensuring the queue reflects the new card positions.

## Retrieved Lessons
- **K1 (G) in SPLIT**: Move the left G card to the front (position 1) when the two G cards are split (one in each half). This is supported by the rule in `state-prediction-q10-h10`.
- **K1 (G) in SPLIT**: Swap the left G card with the card in position 3 if the split occurs between positions 1 and 4. This is observed in `state-prediction-q10-h11`, though it may vary based on exact positions.

## Execution Checklist
- **State Check**: Confirm the two cards of the inspected color (G for K1) are split (one in each half).
- **Action**: Move the left G card to the front (position 1) if the split occurs between positions 1 and 4. If the split occurs between positions 2 and 4, swap the left G card with the card in position 3.
- **Validation**: Ensure the new queue reflects the rearrangement rule applied.

## Cautions
- The rule for K1 in SPLIT may vary depending on the exact positions of the split cards. Always verify against the current observation.
- If the action leaves the queue unchanged, it still costs one action. Ensure the rule is applied only when the state requires a change.
- The skill assumes consistent rule application for key-case pairs; environmental feedback may override expected outcomes.

Current observations and environment feedback always override this skill.