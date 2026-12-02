# Predict Queue After K2 Press (SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the resulting queue state after pressing K2 when blue cards are in SPLIT positions (one in left half, one in right half).

## Possible Strategies
1. Identify blue cards in the current queue
2. Confirm SPLIT position configuration (one in positions 1-3, one in 4-6)
3. Apply K2-specific SPLIT rearrangement rule (swap blue cards between positions)
4. Calculate new queue state based on position swap

## Retrieved Lessons
- From "state-prediction-q01-h13": When K2 is pressed and blue cards are SPLIT, the two blue cards are swapped between their positions.
- From "state-prediction-q01-h08": K2 swaps blue cards when they are in SPLIT configuration.
- From "color-based-card-rearrangement": Key presses trigger deterministic rearrangements based on color-specific spatial configurations.

## Execution Checklist
1. Locate blue cards in current queue: B83 (position 2) and B5 (position 5)
2. Verify SPLIT configuration: One blue card in left half (positions 1-3), one in right half (positions 4-6)
3. Apply K2 SPLIT rule: Swap the positions of the two blue cards
4. Construct new queue with swapped blue cards:
   - Original: [G91, B83, G77, R73, B5, R58]
   - After swap: [G91, B5, G77, R73, B83, R58]

## Cautions
- This solution assumes the K2 SPLIT rule is consistent across all states (swap blue cards between positions)
- No evidence exists for K2 behavior when blue cards are in BOTH_LEFT or BOTH_RIGHT configurations
- The queue contains six distinct cards with each color appearing exactly twice

Current observations and environment feedback always override this skill.