# Q07 K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue state prediction for card rearrangement tasks in Instance Q07 when pressing K1 with SPLIT position case (blue cards split between left and right halves).

## Possible Strategies
1. Identify blue cards in the current queue (B86 at position 2, B6 at position 5)
2. Apply K1-specific SPLIT rearrangement rule from observed trajectories
3. Construct new queue state based on permutation patterns

## Retrieved Lessons
- From `state-prediction-q07-h03`: When K1 is pressed with SPLIT case, the left blue card (position 3) swaps with position 5 and the right blue card (position 6) remains unchanged.
- From `state-prediction-q07-h14`: For K1 SPLIT, the right blue card may move to position 3 or 5 depending on its initial location.
- From `q07-rearrangement-pattern`: Apply key-specific permutation rules conditioned on card position branches.

## Execution Checklist
1. **Identify inspection color**: K1 inspects blue (B)
2. **Locate blue cards**: 
   - B86 at position 2 (left half)
   - B6 at position 5 (right half)
3. **Determine branch**: SPLIT (one blue in positions 1-3, one in 4-6)
4. **Apply K1-SPLIT rule**: 
   - Swap left blue card (position 2) with position 5
   - Right blue card (position 5) moves to position 3
5. **Construct next_state**:
   - Original queue: [R86, B86, G51, R69, B6, G1]
   - After applying rule: [R86, B6, G51, R69, B86, G1]

## Cautions
- Rule application assumes consistent key-branch behavior observed in trajectories H03 and H14
- No explicit rule table provided for K1-SPLIT in this specific configuration
- If blue cards are not in SPLIT configuration, this rule does not apply

Current observations and environment feedback always override this skill.