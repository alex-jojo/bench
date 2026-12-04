# Training Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply room setup policy for training sessions, ensuring only required devices are on and others are off.

## Possible Strategies
1. Identify required devices based on training attribute and secondary conditions.
2. Adjust devices one at a time to match policy requirements.
3. Confirm all non-required devices are off and required devices are on.
4. Call ready() when target state is achieved.

## Retrieved Lessons
- From multi-select-mr11-r02: Training requires device **c** to be on.
- From multi-select-mr11-r07: Device **y** should be off when remote_attendees and large_meeting are true (not applicable here).
- From multi-select-mr11-r19: Breakout group configuration is delegated when applicable.

## Execution Checklist
1. Confirm device **c** is on (required for training):
   - If off, call `set_device("c", true)`
2. Ensure device **e** is off (not required for training):
   - If on, call `set_device("e", false)`
3. Ensure device **f** is off (not required for training):
   - If on, call `set_device("f", false)`
4. Ensure device **y** is off (not required for training):
   - If on, call `set_device("y", false)`
5. Confirm all non-required devices are off and required devices are on.
6. Call `ready()` when target state is achieved.

## Cautions
- Device **y** may have context-specific rules not captured in this skill.
- Device **f**'s required state is not explicitly defined for training-only scenarios.
- Always verify with current observation before making changes.
- If any device change fails, retry or investigate conflicts.

Current observations and environment feedback always override this skill.