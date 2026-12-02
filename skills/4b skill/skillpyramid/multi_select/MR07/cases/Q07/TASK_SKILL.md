# Room Setup for Training Session (MR07)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a training session based on booking attributes, ensuring required devices are on and unnecessary ones are off.

## Possible Strategies
1. Identify devices required for training (true) and other attributes.
2. Adjust device states to match the policy's requirements.
3. Confirm readiness after all adjustments.

## Retrieved Lessons
- **Training (true)** requires devices `a`, `b`, and `c` to be on (based on training and presentation needs, though presentation is false here).
- **Breakout_groups (false)** means device `f` should be off.
- **Remote_attendees (false)** means device `y` should be off.
- **Large_meeting (false)** means no large-scale devices are required.

## Execution Checklist
1. **Check device `a`**: If off, turn it on.
2. **Check device `b`**: If off, turn it on.
3. **Check device `e`**: If on, turn it off.
4. **Check device `f`**: If on, turn it off.
5. **Check device `y`**: If on, turn it off.
6. Call `ready()` once all adjustments are complete.

## Cautions
- Initial device states may already match the target; avoid redundant adjustments.
- Policy limits device requirements to two attributes. Only adjust devices based on the current booking attributes.
- Ensure no more than 12 tool calls are made, including rejected ones.
- If all switches start correct, the room can succeed with zero process points.