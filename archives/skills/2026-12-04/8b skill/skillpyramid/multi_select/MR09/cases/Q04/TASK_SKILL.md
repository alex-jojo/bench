# Room Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on breakout groups, presentation, and remote attendees attributes using device policies, then validate against initial observation.

## Possible Strategies
1. Ensure device x is off for breakout groups using the `device-x-off-breakout-groups` skill.
2. Turn on device f for remote attendees and breakout groups as per multi-select-mr09-r05.
3. Verify devices a, b, d, e are on (initial state) and confirm no other devices are required.

## Retrieved Lessons
- **Breakout Groups (breakout_groups = true):** Device x must be off (from `device-x-off-breakout-groups`).
- **Remote Attendees (remote_attendees = true):** Device f must be on (from multi-select-mr09-r05).
- **Presentation (presentation = true):** Device a must be on (from multi-select-mr09-r20).
- **Initial State:** Devices a, b, d, e are already on; device f is off.

## Execution Checklist
1. **Check breakout_groups:**  
   - If true, ensure device x is off (already off in initial state, no action needed).
2. **Check remote_attendees and breakout_groups:**  
   - Turn on device f (initially off, requires action).
3. **Verify presentation:**  
   - Device a is already on (no action needed).
4. **Confirm all required devices are on:**  
   - a, b, d, e, f must be on; others must be off.
5. **Call ready()** when all adjustments are complete.

## Cautions
- Device f may require additional verification if the policy depends on other attributes (e.g., training).
- Ensure no other devices (e.g., c, y) are left on unintentionally.
- Reserve one call for `ready()` to confirm the final state.

Current observations and environment feedback always override this skill.