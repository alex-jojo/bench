# Room Setup with Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room based on booking attributes (breakout groups, presentation, remote attendees) and ensure all required devices are on while non-required devices are off.

## Possible Strategies
1. **Identify Target States**: Use policy rules tied to booking attributes (breakout_groups, remote_attendees, presentation) to determine which devices should be on/off.
2. **Adjust Devices**: Set one switch at a time, verifying the updated state after each change.
3. **Confirm Readiness**: Call `ready()` when all required devices are on and non-required devices are off.

## Retrieved Lessons
- **Breakout Groups (true)**: Device `d` must be off (per R01), and devices `a` and `b` should remain on.
- **Remote Attendees (true)**: Devices `a` and `b` are left on (per R18), and device `c` is off.
- **Presentation (true)**: No explicit device rules, but assumes general room functionality (devices `a` and `b` remain on).

## Execution Checklist
1. **Check Device `d`**:  
   - Current state: **On** (from initial observation).  
   - Required state: **Off** (per breakout_groups rule in R01).  
   - **Action**: Call `set_device("d", false)`.  

2. **Verify Other Devices**:  
   - **Device `a`**: Already on (required by breakout_groups).  
   - **Device `b`**: Already on (required by remote_attendees).  
   - **Device `c`**: Already off (per R18).  
   - **Device `e`**: Already on (no explicit rule, but retained from initial state).  
   - **Device `f`**: No rule applies; assume off unless required by untested policies.  

3. **Call `ready()`**:  
   - Confirm all required devices are on (`a`, `b`, `e`).  
   - Ensure all non-required devices are off (`c`, `d`, `f`).  
   - **Action**: Call `ready()` with remaining calls.

## Cautions
- **Unresolved Rules**: No explicit rule for `presentation` or `training` (both false here). Assume general room functionality for `a` and `b`.  
- **Device `f`**: No rule applies; if required, it may need manual verification.  
- **Policy Gaps**: If `task_success` fails, check for unaccounted devices (e.g., `f`) or conflicting rules.  

Current observations and environment feedback always override this skill.