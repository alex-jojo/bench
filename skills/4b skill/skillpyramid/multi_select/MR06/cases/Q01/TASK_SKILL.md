# Setup Meeting Room with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room when no specific attributes (presentation, remote attendees, training, large meeting, breakout groups) are active. The setup must follow the venue's fixed policy and ensure only required devices are enabled.

## Possible Strategies
1. **Identify universally required devices**: Main lighting (`a`) is always required per the fixed setup policy.
2. **Verify attribute states**: Since all attributes are false, no device is required beyond the fixed policy.
3. **Enable only required devices**: Activate `a` and confirm readiness.

## Retrieved Lessons
- **Main lighting (`a`)** is universally required for any meeting, as per the fixed setup policy.
- **No attributes are active**, so no devices are required beyond the fixed policy.
- **Device `b` (Door occupancy sign)** is not explicitly required in this scenario, as no attribute mandates it.

## Execution Checklist
1. **Check attributes**: Confirm `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all false.
2. **Enable main lighting**: Call `enable_device("a")` to activate the universally required device.
3. **Confirm readiness**: Call `ready()` to finalize the setup.

## Cautions
- **Do not enable unnecessary devices**: Only `a` is required. Avoid enabling `b`, `c`, `d`, `e`, `f`, `x`, or `y` unless explicitly required by the policy.
- **Verify the final on-list**: Ensure only `a` is enabled before calling `ready()`. Missing or extra devices cause failure.
- **Fixed policy applies**: The venue's fixed setup policy mandates `a` regardless of attributes.

Current observations and environment feedback always override this skill.