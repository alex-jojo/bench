# Card Queue Rearrangement for K3-SPLIT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 when the two red cards are in a SPLIT configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the two red cards in the queue
2. Confirm they are in SPLIT positions (one in first half, one in second half)
3. Apply the K3-SPLIT rearrangement rule: move the right red card to front position and left red card to position 3
4. Maintain other card positions unchanged

## Retrieved Lessons
- From "card-position-rearrangement": The branch type must be accurately determined based on card positions
- From "state-prediction-q12-h03": K3-SPLIT cases require specific position swaps to achieve the transformation

## Execution Checklist
1. Identify the two red cards in the queue (R98 and R38 in this case)
2. Confirm their positions are SPLIT (R98 at position 1, R38 at position 6)
3. Apply the K3-SPLIT rule: 
   - Move R38 (position 6) to front (position 1)
   - Move R98 (position 1) to position 3
4. Maintain other cards in their original positions:
   - Position 2: B62
   - Position 4: G1
   - Position 5: G51
   - Position 6: B54

## Cautions
- This rule applies only to confirmed K3-SPLIT cases
- The transformation assumes the rule is to move right red to front and left red to position 3
- No explicit rule table was provided, so this solution is based on pattern analysis from related skills
- If the environment feedback contradicts this prediction, the rule should be re-evaluated

Current observations and environment feedback always override this skill.