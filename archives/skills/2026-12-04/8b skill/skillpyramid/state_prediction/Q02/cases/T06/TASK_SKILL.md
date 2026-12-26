# Color-Based Card Rearrangement for K2 Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (green) when the color cards are in a split configuration (one in each half).

## Possible Strategies
1. Identify the positions of both green cards in the current queue
2. Apply the split case rearrangement rule for K2 (green)
3. Calculate the new positions based on observed patterns from retrieved skills

## Retrieved Lessons
- **K2 (Green) Split Rule**: When green cards are split (one in each half), pressing K2 moves the leftmost green card to the right half (position 6) and the rightmost green card to the left half (position 3) [state-prediction-q02-h09].
- **Consistent Behavior**: The same key and case always produce identical outcomes [color-based-card-rearrangement-rule].
- **Position Mapping**: Split cases involve one card in positions 1-3 and one in positions 4-6 [state-prediction-q02-h04].

## Execution Checklist
1. **Identify Green Cards**: Current queue shows G54 (position 3) and G82 (position 6)
2. **Apply Split Rule**: 
   - Move leftmost G (position 3) to right half (position 6)
   - Move rightmost G (position 6) to left half (position 3)
3. **Predict New Queue**: 
   - Position 3: G82 (from original position 6)
   - Position 6: G54 (from original position 3)
   - All other cards remain unchanged

## Cautions
- Ensure no position overlaps occur during rearrangement
- Verify the same key-case rule applies consistently
- Account for action cost even if queue appears unchanged

Current observations and environment feedback always override this skill.