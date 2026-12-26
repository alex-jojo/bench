# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices (switches) according to a fixed policy derived from booking attributes (breakout_groups, presentation, remote_attendees, etc.) to ensure the room is ready for the meeting.

## Possible Strategies
1. Evaluate booking attributes (breakout_groups, presentation, remote_attendees) to determine required device states.
2. Apply attribute-specific rules from historical records (e.g., "turn off x/y when breakout_groups is true").
3. Adjust switches one at a time using set_device() to match the target configuration.
4. Confirm readiness with ready() only when all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Device states are determined by combinations of booking attributes (e.g., breakout_groups + presentation) against a fixed policy.
- **multi-select-mr03-r20**: When breakout_groups is true, devices x and y should be off. When presentation and training are both true, devices a and c should be on.
- **multi-select-mr03-r13**: When presentation, training, and breakout_groups are all true, devices a, b, c, d, f should be on, and y should be off.

## Execution Checklist
1. **Analyze booking attributes**:
   - breakout_groups: true
   - presentation: true
   - remote_attendees: true
   - training: false
   - large_meeting: false

2. **Determine required device states**:
   - From historical records, when breakout_groups is true, devices **x** and **y** should be **off**.
   - When presentation is true, devices **a, b, c, d, f** are typically required (as seen in similar scenarios like R13).
   - Since training is false, rules involving training (e.g., a/c being on) may not apply directly.

3. **Check current device state**:
   - Devices **a, b, c, d, f** are already **on** (matches required state for presentation).
   - Devices **x** and **y** are **off** (matches breakout_groups requirement).
   - No other devices are mentioned in the initial observation, so assume they are off.

4. **Confirm readiness**:
   - All required devices (a, b, c, d, f) are on.
   - All excluded devices (x, y) are off.
   - No conflicting attributes (e.g., training is false, so no additional rules apply).
   - Call `ready()` to confirm the room is ready.

## Cautions
- Device-specific policy rules are inferred from historical records and may not be explicitly defined in the current context.
- Cannot assume device functions without explicit catalog information.
- If task_success is false, re-evaluate device states, especially for untested combinations (e.g., presentation + breakout_groups without training).
- Ensure no additional devices (e.g., e, g) are required based on untested attributes.

Current observations and environment feedback always override this skill.