# Predict Queue After K3 Press (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue transformations when pressing K3 (inspects B) with the BOTH_LEFT branch condition in instance Q04.

## Possible Strategies
1. Identify the two B cards in the current queue
2. Confirm they are in positions 1-3 (BOTH_LEFT)
3. Apply the K3/BOTH_LEFT rearrangement rule from Q04-specific patterns
4. Compute the new queue configuration

## Retrieved Lessons
- From **state-prediction-q04-h20**: When K3 is pressed and both B cards are in the left half (BOTH_LEFT), positions 1 and 3 are swapped.
- From **state-prediction-q04-h12**: Confirmed that K3/BOTH_LEFT operations involve specific position swaps rather than rotations.
- From **key-color-branch-rearrangement-pattern**: The general framework of applying key-specific rules based on branch conditions.

## Execution Checklist
1. **Identify B cards**: In current queue [R29, B20, B89, R31, G37, G35], B cards are at positions 2 and 3
2. **Validate branch**: Both B cards are in positions 1-3 → satisfies BOTH_LEFT condition
3. **Apply K3/BOTH_LEFT rule**: Swap positions 1 and 3
   - Before: [R29, B20, B89, R31, G37, G35]
   - After swap: [B89, B20, R29, R31, G37, G35]
4. **Verify consistency**: No other changes occur to the queue

## Cautions
- This rule applies specifically to instance Q04 and may not generalize to other instances
- The K3/BOTH_LEFT rule is derived from observed patterns in trajectory H20-step1
- Avoid applying this rule to untested branches (e.g., K3/BOTH_RIGHT or K3/SPLIT)

Current observations and environment feedback always override this skill.