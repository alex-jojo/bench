# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color B and case SPLIT, based on color-position rules and observed patterns.

## Possible Strategies
1. Identify the two B cards in the current queue
2. Determine the case (SPLIT) and apply the rule
3. Reverse the order of the two B cards
4. Preserve other cards in their original positions

## Retrieved Lessons
- **Color swapping rule**: Pressing K1 reverses the order of the two B cards regardless of their positions (state-prediction-q05-h14)
- **Case-based positioning**: SPLIT case requires swapping cards in different halves (state-prediction-q05-h12)
- **Consistent reversal**: All key presses reverse the order of the two inspected color cards (state-prediction-q05-h15)

## Execution Checklist
1. Locate both B cards in the current queue
   - Current queue: R17 (1), B21 (2), R3 (3), G26 (4), B51 (5), G40 (6)
2. Confirm case is SPLIT (one B in each half)
   - B21 (position 2) in left half, B51 (position 5) in right half
3. Apply reversal rule for K1 (B)
   - Swap positions of B21 and B51
4. Construct new queue:
   - Position 1: R17
   - Position 2: B51
   - Position 3: R3
   - Position 4: G26
   - Position 5: B21
   - Position 6: G40

## Cautions
- Case rules override position labels
- Swapping always occurs regardless of initial positions
- This pattern holds for all recorded trajectories
- Current observations and environment feedback always override this skill