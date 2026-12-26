# Conditional Room Configuration for Presentations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional device setup for meeting rooms based on booking attributes, specifically when a presentation is scheduled.

## Possible Strategies
1. Evaluate the current booking attributes (presentation, remote_attendees, training, etc.)
2. Apply attribute-specific rules from historical data to determine required device states
3. Adjust devices one at a time using set_device
4. Confirm configuration with ready() when complete

## Retrieved Lessons
- From "conditional-device-configuration": Devices may depend on up to two attributes, with priority given to explicitly true attributes.
- From "multi-select-mr12-r20": Device `a` should be on when presentation is true. Other devices may be required based on additional attributes.
- From "multi-select-mr12-r16": When presentation is true and remote_attendees is true, devices `a`, `b`, `c`, and `d` are required. This suggests that `a`, `b`, and `d` may be core presentation devices.

## Execution Checklist
1. **Verify current booking attributes**: Confirm that only `presentation` is true (remote_attendees, training, large_meeting, breakout_groups are false).
2. **Check initial device states**: Devices `a`, `b`, `d`, and `e` are currently on.
3. **Apply attribute-specific rules**:
   - Device `a` must be on (confirmed by multi-select-mr12-r20).
   - Devices `b` and `d` appear to be core presentation devices (based on multi-select-mr12-r16 and r17).
   - Device `e` is not explicitly required by any rule when only presentation is true.
4. **Adjust devices**:
   - Ensure `a`, `b`, and `d` remain on.
   - Turn off `e` if it is not required for the current setup.
5. **Confirm completion**:
   - Call `ready()` only when all required devices are on and non-required devices are off.

## Cautions
- Device catalog specifics are not fully defined; assumptions about device functions (e.g., projector, screen) may be necessary.
- Limited historical data for scenarios with only presentation = true; rules are inferred from similar cases.
- If `e` is part of a base setup (always on), turning it off may be incorrect. Further verification may be needed if the task fails.

Current observations and environment feedback always override this skill.