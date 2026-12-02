# Color-Specific Key-Driven Card Rearrangement Based on Positional Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K1 (color B) with positional case BOTH_RIGHT.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Determine their positions (both in right half: positions 4–6).
3. Apply the rearrangement rule for BOTH_RIGHT: swap the two B cards within the right half.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement**: Swap cards within the same half (BOTH_LEFT/BOTH_RIGHT) when both target cards are in the same half.
- **state-prediction-q12-h09**: When both cards are in the right half, they are swapped and moved to the left half (positions 3 and 5).
- **state-prediction-q12-h20**: For BOTH_RIGHT, swap the two cards with the first and last positions. However, this conflicts with the color-specific skill's rule of swapping within the same half.

## Execution Checklist
- **Identify target cards**: Locate B8 (pos 4) and B91 (pos 5).
- **Determine positional case**: Both cards are in positions 4–6 (BOTH_RIGHT).
- **Apply rearrangement rule**: Swap B8 and B91 within the right half (positions 4 and 5).

## Cautions
- The same key and case always use the same rearrangement rule.
- Pressing a key that leaves the queue unchanged still costs an action.
- Conflicting rules between skills (e.g., state-prediction-q12-h20 vs color-specific skill) require prioritizing the most relevant retrieved skill.

Current observations and environment feedback always override this skill.