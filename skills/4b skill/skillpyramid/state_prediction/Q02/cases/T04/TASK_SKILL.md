# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules for K3 (R) with case BOTH_RIGHT.

## Possible Strategies
1. Identify the color inspected by K3 (R) and locate both R cards in the queue.
2. Apply the rearrangement rule for BOTH_RIGHT case: swap the two R cards with the cards in positions 3 and 5.
3. Execute the swap and verify the new queue state.

## Retrieved Lessons
- **K3 (R) in BOTH_RIGHT**: Swap the two R cards with the cards in positions 3 and 5 (as per state-prediction-q02-h12).
- **Color pairing**: R cards are swapped with the other color (B) cards in specific positions.
- **Positional constraints**: Ensure the swap adheres to the specified positional grouping rules.

## Execution Checklist
1. **Identify Key and Color**: Confirm K3 (R) and its assigned color (R).
2. **Locate R Cards**: Check the current positions of the two R cards in the queue. In the initial queue, R58 is at position 4 and R25 is at position 6 (both in the right half).
3. **Apply Rearrangement Rule**: Swap R58 (position 4) and R25 (position 6) with the cards in positions 3 (G36) and 5 (B9).
4. **Execute Swap**: 
   - Position 3: R58
   - Position 4: G36
   - Position 5: R25
   - Position 6: B9
5. **Verify Outcome**: Confirm the new queue reflects the correct card positions after the swap.

## Cautions
- Ensure the color and case are correctly identified before applying the rearrangement rule.
- Verify that the swap adheres to the positional grouping constraints (BOTH_RIGHT).
- If the queue remains unchanged, confirm it aligns with the documented rules for the key's color and branch.
- Current observations and environment feedback always override this skill.