# Queue Rearrangement for K3 (R) - BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (which inspects red cards) when both red cards are in the right half (positions 4-6).

## Possible Strategies
1. Identify the positions of both red cards in the current queue
2. Apply the K3-BOTH_RIGHT rearrangement rule (swap positions 2 and 6)
3. Construct the new queue state based on the rule

## Retrieved Lessons
- From `state-prediction-q10-h09`: When K3 is pressed and red cards are in BOTH_RIGHT configuration, positions 2 and 6 are swapped. Example: `[B42, B6, G98, R81, G68, R3]` → `[B42, R3, G98, R81, G68, B6]` after K3 press.

## Execution Checklist
1. **Verify Configuration**: Confirm both red cards are in positions 4-6 (BOTH_RIGHT)
   - Current queue: `G78, B60, B27, R63, R84, G1` → red cards at positions 4 and 5 (R63, R84)
2. **Apply Rule**: Swap positions 2 and 6
   - Position 2: `B60` → becomes position 6
   - Position 6: `G1` → becomes position 2
3. **Construct New Queue**:
   - Positions 1, 3, 4, 5 remain unchanged
   - New queue: `G78, G1, B27, R63, R84, B60`

## Cautions
- This rule applies only when red cards are in BOTH_RIGHT configuration (positions 4-6)
- If the configuration changes (e.g., split or both left), different rules apply
- Always verify the current queue state before applying the rule

Current observations and environment feedback always override this skill.