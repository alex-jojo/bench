# Q07 K3 BOTH_RIGHT Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (inspects G) when both G cards are in positions 4-6 (BOTH_RIGHT) for Instance Q07.

## Possible Strategies
1. Identify G cards in current queue (positions 4 and 6: G85 and G19)
2. Apply K3's rearrangement rule for BOTH_RIGHT case: move G cards to positions 4 and 5, and swap the card in position 4 with the card in position 6
3. Construct new queue based on this rule

## Retrieved Lessons
- From `state-prediction-q07-h19`: When K3 is pressed and both G cards are in positions 4-6 (BOTH_RIGHT), the card in position 4 swaps with the card in position 6, and the G cards move to positions 4 and 5.
- From `q07-rearrangement-pattern`: Branch determination must be accurate based on current card positions, and permutation rules are derived from observed trajectories.

## Execution Checklist
1. **Verify G card positions**: Confirm both G cards are in positions 4-6 (BOTH_RIGHT)
   - Current queue: G85 (pos 4), G19 (pos 6) → Valid case
2. **Apply K3-BOTH_RIGHT rule**: 
   - Move card from position 4 (G85) to position 6
   - Move card from position 6 (G19) to position 5
   - Move card from position 5 (B98) to position 4
3. **Construct new queue**:
   - Original queue: [R41, B97, R29, G85, B98, G19]
   - After rearrangement: [R41, B97, R29, B98, G19, G85]

## Cautions
- This rule is inferred from trajectory H19 and may not account for all edge cases
- No explicit rule table is provided; assumptions are based on observed patterns
- If actual rule differs from inferred pattern, this prediction may fail

Current observations and environment feedback always override this skill.