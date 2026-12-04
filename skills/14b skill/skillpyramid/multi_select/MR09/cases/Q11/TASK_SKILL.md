# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply room setup policy for bookings with breakout groups, large meetings, presentations, remote attendees, and training sessions by configuring devices a, b, c, d, f, x, y according to attribute combinations.

## Possible Strategies
1. Prioritize breakout_groups configuration (a,b on, d,x off)
2. Apply large_meeting policy (f,y off)
3. Enable training/presentation requirements (a,b,c on)
4. Ensure remote_attendees infrastructure (y on if needed)
5. Verify all non-required devices are off
6. Confirm final configuration with ready()

## Retrieved Lessons
- breakout-groups-configuration: When breakout_groups is true, devices a and b must be on, d and x must be off
- multi-select-mr09-r07: When training and presentation are true, a,b,c must be on and f,y must be off
- multi-select-mr09-r11: When breakout_groups and large_meeting are true, f and y must be off
- multi-select-mr09-r16: When presentation and remote_attendees are true, a,b,c,d must be on and f,x must be off

## Execution Checklist
1. Check current device states (on-list) and booking attributes
2. Apply breakout_groups configuration:
   - Set a and b to on
   - Set d and x to off
3. Apply large_meeting configuration:
   - Set f and y to off
4. Apply training/presentation configuration:
   - Set c to on
5. Verify all required devices (a,b,c) are on
6. Verify all non-required devices (d,f,x,y) are off
7. Call ready() when all conditions are met

## Cautions
- Conflicting rules may require prioritization (e.g., y state depends on both remote_attendees and large_meeting)
- Initial device states may require correction (x and y are on in current observation)
- Must avoid exceeding 12 allowed calls including failed attempts
- Policy evaluation must consider up to two attributes per device decision

Current observations and environment feedback always override this skill.