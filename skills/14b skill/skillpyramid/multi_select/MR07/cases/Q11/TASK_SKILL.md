# Meeting Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based device configuration for a room with breakout groups, large meetings, presentations, remote attendees, and training sessions.

## Possible Strategies
1. Identify active booking attributes (breakout_groups, large_meeting, presentation, remote_attendees, training).
2. Apply device-attribute mappings from retrieved skills to determine required device states.
3. Adjust devices sequentially, verifying each change with the updated on-list.
4. Confirm completion with `ready()` when all required devices are on and excluded devices are off.

## Retrieved Lessons
- **attribute-based-device-configuration**: Devices are determined by up to two attributes (e.g., breakout_groups + large_meeting → a, b on; e, y off).
- **multi-select-mr07-r13**: Training + breakout_groups → b, c, e, f on; remote_attendees false → d, y off.
- **multi-select-mr07-r20**: Presentation + training + breakout_groups → a, c, e on; x, y off.
- **multi-select-mr07-r02**: Breakout_groups true → e, f on; a, x off.
- **multi-select-mr07-r09**: Presentation + large_meeting → a, b, c, e on; d, x off.

## Execution Checklist
1. **Initial Observation**: Current on-list is [x, y]. Booking attributes: breakout_groups, large_meeting, presentation, remote_attendees, training all true.
2. **Device Mapping**:
   - **a**: Required by presentation (r09), training + breakout_groups (r13), and presentation + remote_attendees (r16). Turn on if not already on.
   - **b**: Required by training + breakout_groups (r13), presentation + remote_attendees (r16), and breakout_groups + large_meeting (r03). Turn on if not already on.
   - **c**: Required by training + breakout_groups (r13), presentation + training (r12), and presentation + remote_attendees (r16). Turn on if not already on.
   - **d**: Required by presentation + remote_attendees (r16) and possibly remote_attendees + large_meeting (r10). Turn on if not already on.
   - **e**: Required by breakout_groups + large_meeting (r03), training + breakout_groups (r13), and presentation + large_meeting (r09). Turn on if not already on.
   - **f**: Required by training + breakout_groups (r13) and breakout_groups + remote_attendees (r05). Turn on if not already on.
   - **x**: Initially on but must be turned off per breakout_groups + large_meeting (r03) and presentation + training (r12).
   - **y**: Must be off per breakout_groups + large_meeting (r03) and presentation + training (r12).
3. **Action Sequence**:
   - Turn off `x` and `y` (initially on).
   - Turn on `a`, `b`, `c`, `d`, `e`, `f` (if not already on).
   - Verify final on-list matches [a, b, c, d, e, f].
4. **Final Check**: Call `ready()` when all required devices are on and excluded devices are off.

## Cautions
- Conflicts may arise if multiple attribute combinations apply to the same device (e.g., e is on in some rules but off in others). Prioritize rules with the most active attributes (e.g., training + breakout_groups).
- Ensure no device is toggled more than once to avoid zero rewards for repeated actions.
- If `ready()` fails, recheck device states against the latest observation and rules.

Current observations and environment feedback always override this skill.