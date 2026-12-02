# Meeting Room Setup Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms by applying attribute-driven device policies, ensuring required devices are on and others are off based on booking attributes.

## Possible Strategies
1. Evaluate booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Determine required device states using attribute combinations
3. Compare with initial observation state
4. Sequentially adjust switches to match target configuration
5. Confirm readiness when all requirements met

## Retrieved Lessons
- **Attribute-Driven Policy**: Use the fixed setup policy to determine device states based on attribute combinations (e.g., presentation requires devices a, b, d, e).
- **State Comparison**: If initial state matches target configuration, call `ready()` immediately.
- **Device Adjustment**: For each device, check if it should be on/off based on attributes and adjust accordingly.
- **Call Limit**: Reserve one call for final `ready()` confirmation.

## Execution Checklist
1. **Check Booking Attributes**: 
   - presentation: true
   - remote_attendees: false
   - training: false
   - large_meeting: false
   - breakout_groups: false

2. **Determine Required Devices**: 
   - For `presentation: true`, ensure devices `a`, `b`, `d`, `e` are on (already on in initial state).
   - For `remote_attendees: false`, ensure devices not related to remote participation are off (no action needed as initial state matches).

3. **Verify Initial State**: 
   - Confirm devices `a`, `b`, `d`, `e` are already on.
   - Ensure no other devices are on (none reported in initial state).

4. **Final Confirmation**: 
   - Call `ready()` since all required devices are on and others are off.

## Cautions
- If initial state already matches target configuration, no adjustments are needed.
- Avoid changing devices not specified by the policy to prevent unintended state changes.
- Reserve one call for the final `ready()` confirmation.
Current observations and environment feedback always override this skill.