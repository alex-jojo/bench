# Color-Positional Rearrangement for K1/R Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Red inspection) with a BOTH_RIGHT position case, applying consistent color-position rules.

## Possible Strategies
1. **Identify R card positions**: Locate both Red cards in the current queue.
2. **Apply BOTH_RIGHT rule**: Move both R cards to the left half (positions 1–3) while maintaining their original order.
3. **Reconstruct queue**: Shift original left-half cards to the right to accommodate the moved R cards.

## Retrieved Lessons
- **Color-Position Swap**: Use the atomic skill to move cards between halves based on color and state (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **K1/R Behavior**: For BOTH_RIGHT, move both R cards to the left half (positions 1–3) while preserving their relative order. Original left-half cards shift right to maintain six-card count.

## Execution Checklist
- **Current Queue**: G55 (1), G42 (2), B65 (3), R75 (4), B86 (5), R91 (6)
- **R Card Positions**: R75 (position 4), R91 (position 6) → BOTH_RIGHT
- **Action**: Press K1 to trigger rearrangement
- **Post-Press Queue**:
  - Left half (positions 1–3): R75 (from 4), R91 (from 6), B65 (original position 3)
  - Right half (positions 4–6): G55 (original 1), G42 (original 2), B86 (original 5)

## Cautions
- **No concrete commands**: Relies on inferred rearrangement logic from retrieved skills.
- **State consistency**: Ensure the BOTH_RIGHT case applies before execution.
- **Order preservation**: Verify R cards maintain their original sequence (R75 before R91) in the new left half.

Current observations and environment feedback always override this skill.