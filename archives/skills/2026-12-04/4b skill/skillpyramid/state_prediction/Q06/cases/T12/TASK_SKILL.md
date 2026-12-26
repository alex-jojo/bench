# Key-Color-Position Rearrangement for K3 (R) with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K3 (color R) with the positional case BOTH_RIGHT, ensuring the two R cards are rearranged to the left half.

## Possible Strategies
1. **Identify the target color** (R for K3) and locate both instances in the queue.
2. **Confirm the positional case** (BOTH_RIGHT): both R cards are in positions 4–6.
3. **Apply the rearrangement rule** for BOTH_RIGHT: move both R cards to the left half (positions 1–3).
4. **Output the transformed queue** after the rearrangement.

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrange cards based on color and positional case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **state-prediction-q06-h19**: When both cards are in the right half, move them to the left half.
- **state-prediction-q06-h07**: K3 (R) moves split R cards to the right half, but for BOTH_RIGHT, cards are moved to the left.

## Execution Checklist
1. **Locate R cards**: Check positions 4 and 5 in the initial queue ([B36, B89, G60, R2, R82, G73]).
2. **Confirm case**: Both R cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply rule**: Move both R cards to the left half (positions 1–3).
4. **Rearrange queue**: Swap R cards with existing left half cards (B36, B89, G60) to push them to the right.
5. **Output result**: [R2, R82, B36, B89, G60, G73].

## Cautions
- Ensure the same key and case always use consistent rules (BOTH_RIGHT → left half).
- Verify color assignments match inspection_colors (K3 → R).
- Avoid assuming unchanged queues unless explicitly stated.
- The exact mechanics of rearrangement (e.g., swapping, moving to ends) may vary but are determined by the color and positional state.