# Color-Position Branching Key Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (B) with a SPLIT case by swapping the two blue cards across halves based on color-specific rules.

## Possible Strategies
1. Identify the key (K2) and its color (B).
2. Locate both B cards in the current queue.
3. Confirm the SPLIT case (one B in each half).
4. Swap the right B (in the second half) to the left half (position 4).
5. Generate the next_state with updated positions.

## Retrieved Lessons
- **color-position-branching-key-rearrangement**: Maps keys to colors and applies case-specific rules.
- **state-prediction-q10-h05**: Specifies that for K2 in SPLIT, the right B card moves to the left half (position 4).
- **state-prediction-q10-h10**: Indicates that for K2 in SPLIT, the second half B card is moved to the front, but this is overridden by specific rules for SPLIT cases.

## Execution Checklist
1. **Identify key and color**: K2 → B.
2. **Locate B cards**: B96 (position 2) and B50 (position 5).
3. **Confirm SPLIT case**: One B in first half (position 2), one in second half (position 5).
4. **Swap right B to left half**: Move B50 (position 5) to position 4, and G9 (position 4) to position 5.
5. **Generate next_state**: 
   - Position 1: R93
   - Position 2: B96
   - Position 3: G52
   - Position 4: B50
   - Position 5: G9
   - Position 6: R68

## Cautions
- The same key and case always use the same rearrangement rule.
- Action costs 1 even if the queue remains unchanged.
- Verify B positions before swapping to avoid errors.
- Current observations and environment feedback always override this skill.