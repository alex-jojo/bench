# Room Setup for Presentation Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a presentation by adjusting device states according to the fixed setup policy, ensuring all required devices are on and others are off.

## Possible Strategies
1. Evaluate device requirements based on the `presentation` attribute (true in this case).
2. Verify initial device states against policy requirements.
3. Adjust switches for devices in incorrect states.
4. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **Device State Patterns**: Use patterns from `device-configuration-breakout-groups` (e.g., devices a/b on, d/x off) as a baseline, even if breakout_groups is false.
- **Attribute-Based Evaluation**: Follow the framework from `room-setup-large-meeting-breakout-groups` for evaluating devices against attributes.
- **Minimal Adjustments**: Prioritize only the `presentation` attribute since other attributes (remote_attendees, training, large_meeting, breakout_groups) are false.

## Execution Checklist
- **Check Initial State**: Devices `a`, `b`, `d`, and `e` are already on. Verify if these align with presentation requirements.
- **Adjust Devices**: 
  - If any device is off that should be on for a presentation (e.g., projector `c`), use `set_device(device, true)`.
  - If any device is on that should be off for a presentation (e.g., non-essential lights `x`), use `set_device(device, false)`.
- **Confirm Final State**: Ensure all required devices for a presentation are on and others are off.
- **Call `ready()`**: Once all adjustments are complete and verified.

## Cautions
- **Action Space Limitations**: Direct device manipulation is restricted; use `set_device` only when necessary.
- **Policy Compliance**: Evaluate each device against the `presentation` attribute only, as other attributes are false.
- **Initial State Accuracy**: The initial observation may already have correct device states; avoid redundant adjustments.
- **No Overriding**: Do not alter devices already in the correct state as per the policy.

Current observations and environment feedback always override this skill.