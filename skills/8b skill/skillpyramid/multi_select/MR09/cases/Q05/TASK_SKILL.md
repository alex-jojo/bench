# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on session attributes and attendee profiles while adhering to the venue's fixed setup policy.

## Possible Strategies
1. Analyze session attributes to determine device requirements
2. Enable devices sequentially based on confirmed policy requirements
3. Confirm room readiness with the final ready() call

## Retrieved Lessons
- **Remote attendees require Video conferencing terminal (d)**: Confirmed by historical records where enabling d yielded reward when remote_attendees = true.
- **Avoid unnecessary devices**: Devices like f (Shared whiteboard link) and x (Background music) were consistently unrewarded in historical records.
- **Large meeting infrastructure is not required**: Since large_meeting = false, foundational devices a (Main lighting) and b (Door occupancy sign) are not needed.

## Execution Checklist
1. **Check remote_attendees**: True in current profile, requires Video conferencing terminal (d)
2. **Enable Video conferencing terminal (d)** using `enable_device("d")`
3. **Confirm room readiness** with `ready()` after all required devices are enabled

## Cautions
- Do not assume device requirements based on attribute names alone
- Verify device necessity against all five attributes
- Avoid enabling devices not explicitly required by the policy

Current observations and environment feedback always override this skill.