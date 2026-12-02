# Room Setup for Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings using attribute-based rules to ensure all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (large_meeting=true, others false)
2. Determine target device states based on attributes
3. Adjust devices from initial state [c,e,f,y]
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **room-setup-large-meeting-remote**: For large meetings with remote attendees, devices a, b, e should be on. Device c should remain off.
- **set-device-states-by-attributes**: Large meetings require turning off device x (not in current state). Other devices are determined by attribute combinations.
- **multi-select-mr04-r17**: For large meetings without remote attendees, devices a and b should be on, while c and e remain unchanged.

## Execution Checklist
1. **Check initial state**: Devices c, e, f, y are on.
2. **Turn off device c** (initially on, target state off).
3. **Turn off device f** (initially on, target state off).
4. **Turn off device y** (initially on, target state off).
5. **Turn on device a** (initially off, target state on).
6. **Turn on device b** (initially off, target state on).
7. **Call ready()** when all required devices match the target state.

## Cautions
- Assumes attribute-based policy is consistent; verify initial state matches target if large_meeting is true.
- Device f and y may require additional verification if their states depend on untested attributes.
- If untested conditions (e.g., device d) affect success, they remain unaddressed.

Current observations and environment feedback always override this skill.