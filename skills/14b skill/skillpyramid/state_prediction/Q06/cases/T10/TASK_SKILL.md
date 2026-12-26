# Queue Rearrangement for K3 (R) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Q06 instance when pressing K3 (R color) with SPLIT branch, rearranging the queue according to observed rules.

## Possible Strategies
1. Identify both R cards in the queue (positions 1 and 6 in this case)
2. Confirm SPLIT branch (one R in left half, one in right half)
3. Apply the K3-SPLIT rearrangement rule: move the right R card to front and shift all other cards left

## Retrieved Lessons
- From *state-prediction-q06-h10*: K3 (R) with SPLIT rearranges queue as [6,1,2,3,4,5] (move position 6 to front)
- From *state-prediction-q06-h07*: K3 (R) with SPLIT performs a left rotation by 1 (position 6 → 1, others shift right)
- From *state-prediction-q06-h13*: K3 (R) rules are less documented but consistent with above patterns

## Execution Checklist
1. Identify R cards in current queue: R33 (pos1), R55 (pos6)
2. Confirm SPLIT branch (pos1 in left half, pos6 in right half)
3. Apply rule: Move position 6 (R55) to front, then shift positions 1-5 left
   - New queue: [R55, R33, B13, B67, G66, G91]

## Cautions
- This rule applies specifically to K3 with SPLIT branch in Q06 instance
- No evidence for K3 with BOTH_LEFT or BOTH_RIGHT branches
- Always verify branch classification before applying rules

Current observations and environment feedback always override this skill.