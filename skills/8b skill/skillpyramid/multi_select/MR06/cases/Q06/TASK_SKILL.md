# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, remote_attendees) and initial device states to ensure all required devices are on and others are off.

## Possible Strategies
1. Identify required devices based on breakout_groups and remote_attendees attributes
2. Verify current device states against target configuration
3. Adjust switches for devices in incorrect states
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **device-setup-for-training-and-breakout-groups**: 
  - Breakout groups require devices `b`, `e`, and `f` to be on
  - Remote attendees require device `y` to be off
  - General off states: `d`, `f`, and `x` should be off unless explicitly required
- **multi-select-mr06-r06**: 
  - Large meetings with remote attendees require `d` and `x` to be on, but this case has `large_meeting = false`
- **multi-select-mr06-r10**: 
  - Training with remote attendees requires `x` to stay on, but training is false here

## Execution Checklist
1. **Check breakout_groups = true**: 
   - Set `b`, `e`, and `f` to on (if not already on)
2. **Check remote_attendees = true**: 
   - Set `y` to off (if not already off)
3. **Check general off states**: 
   - Set `d`, `f`, and `x` to off (if not already off)
4. **Verify device states**: 
   - Confirm all required devices are on and others are off
5. **Call ready()**: 
   - Only when all required devices are on and others are off

## Cautions
- Relies on fixed policy not fully specified in context
- Initial device states may already match target configuration
- Action space limitations may affect execution
- Untested combinations (e.g., `presentation = true`) are excluded unless evidence supports them

Current observations and environment feedback always override this skill.