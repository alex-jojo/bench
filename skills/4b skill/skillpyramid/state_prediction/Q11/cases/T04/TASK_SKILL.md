# Color-Driven Card Rearrangement Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (R) with BOTH_LEFT case when both R cards are in the left half of the queue.

## Possible Strategies
1. Identify the color key (K1: R) and its associated color.
2. Locate both R cards in the queue. In the initial state, they are at positions 1 (R6) and 3 (R23).
3. Apply the BOTH_LEFT rearrangement rule: move both R cards to the right half (positions 4–6), reversing their order.
4. Adjust the queue by swapping the R cards with the cards in the right half, maintaining the order of other cards.

## Retrieved Lessons
- **color-driven-card-rearrangement-based-on-color-and-position**: Rearranges cards based on color and position, with consistent rules for the same key and case.
- **state-prediction-q11-h01**: Confirms that BOTH_LEFT cards are moved to the right half, reversing their order.
- **state-prediction-q11-h10**: Describes how key presses swap cards based on their positions and color.

## Execution Checklist
1. **Confirm K1 inspects red cards**: The initial queue has R6 and R23.
2. **Locate both R cards**: Positions 1 and 3 (BOTH_LEFT case).
3. **Apply BOTH_LEFT rule**: Move R cards to the right half (positions 4–6), reversing their order.
4. **Adjust the queue**: 
   - R6 (position 1) → position 5
   - R23 (position 3) → position 4
   - Right half cards (G12, G41, B52) shift to the right.
5. **Verify the new queue**: Ensure the R cards are in the right half and the queue has six cards.

## Cautions
- The same key and case use consistent rearrangement rules.
- Pressing a key that leaves the queue unchanged still costs one action.
- Ensure the new queue maintains six distinct cards and adheres to the color-position rules.

Current observations and environment feedback always override this skill.