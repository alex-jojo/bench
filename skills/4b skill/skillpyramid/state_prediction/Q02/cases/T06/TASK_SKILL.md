# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
1. **Identify Key and Color**: Determine the key (K2/G) and its assigned color (G).
2. **Assess Card Positions**: Check the current positions of the two cards of the key's color (G54 at position 3, G82 at position 6).
3. **Apply Rearrangement Rule**: For SPLIT case, swap the right card (position 6) with the left card (position 3).
4. **Execute Action**: Perform the specified rearrangement on the queue.
5. **Verify Outcome**: Confirm the action aligns with the key's color and positional state rules.

## Retrieved Lessons
- **Key-Press Rearrangement Color-Position**: Defines rules for color-position grouping (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **State-Prediction-Q02-H12**: Specifies that for K2 (G) in SPLIT case, the right card is moved to the left half by swapping with the left card.
- **State-Prediction-Q02-H11**: Supports swapping rules for K2 (G) in SPLIT case.

## Execution Checklist
- **Current Queue**: R36 B29 G54 R24 B92 G82
- **Key**: K2 (G)
- **Case**: SPLIT
- **Action**: Swap G cards at positions 3 and 6
- **Resulting Queue**: R36 B29 G82 R24 B92 G54

## Cautions
- The same key and case always use the same rearrangement rule.
- Position-based swaps may vary based on color interactions.
- Current observations and environment feedback always override this skill.