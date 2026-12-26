# Meeting Room Configuration for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room for large meetings with training sessions using attribute-based rules derived from historical records and policy constraints.

## Possible Strategies
Use the booking attributes (training: true, large_meeting: true) to determine device states. Apply rules from historical instances where:
- Training and breakout_groups required devices b, c, e, f (but breakout_groups is false here)
- Remote_attendees: false required device y to be off
- Large meetings might imply additional requirements not explicitly tested in records

## Retrieved Lessons
- From **multi-select-mr07-r13**: When training is true, devices b, c, e, f are often required
- From **multi-select-mr07-r04**: When remote_attendees is false, device y must be turned off
- From **multi-select-mr07-r12**: Training sessions may require devices a, b, c, e to be on
- From **multi-select-mr07-r11**: Training + remote_attendees requires devices b, d, e on and f, y off

## Execution Checklist
1. Verify initial state: devices c, e, f, y are on
2. Turn off device y (based on remote_attendees: false)
3. Check if training requires additional devices:
   - If devices a and b are off, turn them on
   - If devices d or x are on, turn them off
4. Confirm all required devices are on and non-required devices are off
5. Call ready() when configuration matches target

## Cautions
- No explicit rule exists for training + large_meeting combinations
- Must avoid assuming device-function mappings not in policy
- Requires careful tracking of device states across steps
- Must not exceed 12 allowed calls

Current observations and environment feedback always override this skill.