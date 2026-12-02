# Key-Color Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with color B and case SPLIT, based on color-position interactions and rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Determine their positions (B71 at position 1, B52 at position 6 → SPLIT case).
3. Apply the SPLIT rule for K3 (B): swap the two B cards directly.
4. Simulate the key press effect and predict the resulting queue.

## Retrieved Lessons
- **Key-Color Rearrangement**: For SPLIT, swap the two cards of the inspected color (B71 and B52).
- **Case-Specific Rules**: K3 (B) split → swap the two B cards directly.
- **Color-Specific Swap**: All key presses swap the two cards of the assigned color, regardless of case.

## Execution Checklist
- **Locate B Cards**: Confirm B71 (pos 1) and B52 (pos 6).
- **Apply SPLIT Rule**: Swap B71 and B52.
- **Simulate Key Press**: Resulting queue: B52, G51, R45, R71, G42, B71.

## Cautions
- The same key and case always use the same rearrangement rule (swap for SPLIT).
- A press that leaves the queue unchanged still costs one action.
- Current observations and environment feedback always override this skill.