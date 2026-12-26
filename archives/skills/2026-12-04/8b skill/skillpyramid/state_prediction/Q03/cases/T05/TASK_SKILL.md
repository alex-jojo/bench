# Predict Green Split Press Outcome

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when green cards are in a split position case (one in left half, one in right half).

## Possible Strategies
1. Identify green card positions (G94 in 1-3, G1 in 4-6)
2. Apply split case rearrangement rule for K1 inspection
3. Predict new queue state after positional swap

## Retrieved Lessons
- **K1 (G) Split Case Rule**: Move the left G card to position 3 (from state-prediction-q03-h04)
- **Consistent Rearrangement**: Same key/case pair uses identical rules (from color-driven-positional-rearrangement)
- **Positional Swap Mechanics**: Swap left G card with position 3 card (from state-prediction-q03-h11)

## Execution Checklist
1. **Verify Split Case**: Confirm green cards are in positions 1-3 and 4-6 (current: G94 at 2, G1 at 6)
2. **Apply Rule**: Move left G card (position 2) to position 3
3. **Swap Cards**: Exchange card at position 2 (G94) with position 3 (B30)
4. **Output Result**: New queue is [B1, B30, G94, R58, R74, G1]

## Cautions
- Ensure no other rules override this specific K1 split case behavior
- Verify position indices match the current queue configuration
- This rule applies only to split cases; other configurations require different handling

Current observations and environment feedback always override this skill.