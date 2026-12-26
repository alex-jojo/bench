# Configure Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for remote attendees by adjusting device states according to the fixed setup policy and current observation.

## Possible Strategies
1. Identify devices required for remote attendance based on the policy.
2. Verify current device states against target configuration.
3. Adjust switches for incorrect devices while preserving existing correct configurations.
4. Confirm room readiness when all requirements are met.

## Retrieved Lessons
- **multi-select-mr10-r20**: When `remote_attendees` is true, devices `x` and `y` should be turned off. This aligns with the observed outcome where `x` was disabled to achieve a successful setup.
- **multi-select-mr10-r09**: Device `b` is always on, and `x` should be turned off for large meetings. While `large_meeting` is false here, the remote attendance rule takes precedence.
- **multi-select-mr10-r16**: For remote attendees, ensure `a` is on and `x` is off. This matches the current observation where `a` is already on.

## Execution Checklist
1. **Check Current State**: Confirm devices `a` and `x` are on (as per initial observation). 
2. **Adjust Devices**:
   - If `x` is on, turn it off using `set_device("x", false)`.
   - Ensure no other devices are on that should be off (e.g., `y` if required by policy).
3. **Verify Target State**:
   - Confirm `a` is on (already correct).
   - Confirm `x` is off (new requirement for remote attendees).
   - Ensure all other devices are off unless required by policy.
4. **Final Confirmation**: Call `ready()` when all required devices are on and others are off.

## Cautions
- Assume device catalog mappings from retrieved skills; adjust if initial states conflict with policy.
- If `x` is already off, no action is needed. Proceed directly to `ready()`.
- Avoid modifying devices not specified in the policy for remote attendees (e.g., `b`, `c`, `d`, `f`, `y` unless explicitly required).
- Reserve one call to `ready()` for final confirmation.

Current observations and environment feedback always override this skill.