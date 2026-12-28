# Color-Driven Card Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Color-specific card repositioning under constrained cases, particularly for K1 (R) with BOTH_RIGHT case.

## Possible Strategies
1. Identify color (R) and case (BOTH_RIGHT) from the key press and initial queue.
2. Apply the rule to swap first and last cards when both R cards are in the right half (positions 4–6).
3. Generate next_state by performing the swap.

## Retrieved Lessons
- **color-driven-card-rearrangement**: General framework for color-specific repositioning based on key-activated branch rules.
- **state-prediction-q04-h05**: K1 (R) in BOTH_RIGHT swaps first and last cards.

## Execution Checklist
1. **Confirm color and case**: K1 (R) with BOTH_RIGHT.
2. **Identify R cards**: Positions 5 and 6 (R13 and R43).
3. **Swap first and last cards**: 
   - Original queue: [G83, B68, G92, B53, R13, R43]
   - After swap: [R43, B68, G92, B53, R13, G83]
4. **Verify next_state**: Ensure R cards are in positions 1 and 5 (R43 and R13).

## Cautions
- Rules apply strictly based on initial state, not post-action state.
- Ensure color and case match the rule's condition.
- If the resulting case changes (e.g., SPLIT), the rule remains unchanged.