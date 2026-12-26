# Predict Queue After K1 Press with B Case (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color B) with the BOTH_RIGHT positional case.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Verify their positions match the BOTH_RIGHT case (positions 4–6).
3. Apply the color-specific key rule for rearrangement based on the positional case.

## Retrieved Lessons
- **color-specific-key-driven-card-rearrangement-based-on-positional-cases**: Rearrange cards based on their initial positions (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q12-h09**: When both cards are in the same half, swap them within that half.

## Execution Checklist
1. **Identify B Cards**: Locate the two B cards in the queue.  
   - Current queue: `R71 G22 G45 R7 B78 B55` → B cards are at positions 5 and 6 (B78 and B55).
2. **Verify Positional Case**: Confirm both B cards are in positions 4–6 (BOTH_RIGHT).  
   - B78 (position 5) and B55 (position 6) → valid for BOTH_RIGHT.
3. **Apply Rearrangement Rule**: Swap the two B cards within the right half.  
   - Swap B78 (position 5) and B55 (position 6) → new positions: B55 (5), B78 (6).

## Cautions
- Case consistency: Ensure the same key-color pairing uses the same rearrangement rule.
- Positional case determines rearrangement direction. If cards are split, swap to opposite halves.
- Pressing a key that leaves the queue unchanged still costs an action.

Current observations and environment feedback always override this skill.