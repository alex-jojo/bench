# Meeting Room Configuration Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement room setup policy for meetings with no active flags (presentation, remote_attendees, training, large_meeting, breakout_groups all false)

## Possible Strategies
1. Evaluate booking attributes against historical patterns to determine required device states
2. Adjust devices one at a time to match policy-mandated states
3. Confirm readiness when all required devices are on and others are off

## Retrieved Lessons
- From multi-select-mr01-r07: Device state adjustments should consider initial observation and booking attributes
- From multi-select-mr01-r20: Provisional setup logic requires evaluating device requirements against booking flags
- From multi-select-mr01-r15: Room configuration depends on attribute-based device requirements

## Execution Checklist
1. **Analyze Initial State**: Current devices on: a, b, d, e
2. **Evaluate Booking Attributes**: All flags (presentation, remote_attendees, training, large_meeting, breakout_groups) are false
3. **Determine Target States**:
   - When no attributes are active, historical evidence suggests minimal device activation
   - Based on R09 and R12 patterns, devices a, b, c, e are typically activated for presentations/training
   - Since all flags are false, these devices should be off
   - Devices d and e may be essential for basic meeting infrastructure
4. **Adjust Devices**:
   - Turn off a, b, c (if initially on)
   - Keep d and e on (if initially on)
5. **Verify Configuration**: Ensure only d and e are on
6. **Confirm Readiness**: Call ready() when configuration matches target

## Cautions
- Must avoid assuming device requirements without explicit policy evaluation
- Limited calls require efficient state verification
- Initial device states may conflict with policy-mandated targets
- No definitive rules exist for "no active flags" scenarios, requiring careful interpretation of historical patterns

Current observations and environment feedback always override this skill.