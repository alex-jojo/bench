# Configure Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees by turning on required devices and turning off non-required devices based on the unified device configuration policy.

## Possible Strategies
1. **Identify Required Devices**: Based on the booking attributes, determine which devices must be on. For remote_attendees = true, devices `f` and `y` are required to be on.
2. **Verify Current States**: Check the current state of all devices against the policy requirements.
3. **Adjust Switches**: Turn on required devices that are off and turn off non-required devices that are on.
4. **Confirm Readiness**: Call `ready()` when all required devices are on and non-required devices are off.

## Retrieved Lessons
- **Device Configuration Policy**: 
  - `remote_attendees = true` → `f` and `y` must be on.
  - Non-required devices (e.g., `a`, `b`, `d`, `x`) must be off.
- **Trajectory R20**: Confirmed that `x` and `y` should be off for remote_attendees = true, aligning with the policy.
- **Trajectory R07**: Highlighted that `y` is required for remote_attendees = true, reinforcing the need to keep it on.

## Execution Checklist
1. **Check Remote Attendees**: Confirm `remote_attendees = true`.
2. **Turn Off Non-Required Devices**:
   - If device `a` is on, turn it off.
   - If device `b` is on, turn it off.
   - If device `d` is on, turn it off.
   - If device `x` is on, turn it off.
3. **Turn On Required Devices**:
   - If device `f` is off, turn it on.
4. **Verify Final State**:
   - Ensure `f` and `y` are on.
   - Ensure all other devices are off.
5. **Call `ready()`**: Confirm all required devices are on and non-required devices are off.

## Cautions
- **Policy Conflicts**: If conflicting rules exist (e.g., specific trajectories vs. unified policy), prioritize the unified policy unless evidence from a specific trajectory overrides it.
- **Unresolved Devices**: If a device's state is unclear (e.g., `d`), assume it is non-required and turn it off.
- **Initial State**: Always verify the initial device states from the observation before making adjustments.

Current observations and environment feedback always override this skill.