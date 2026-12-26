# Meeting Room Configuration Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven device setup for meetings with breakout groups, presentations, and remote attendees.

## Possible Strategies
Determine device states by evaluating combinations of breakout_groups, presentation, and remote_attendees attributes against the fixed setup policy, adjusting devices iteratively while tracking call limits.

## Retrieved Lessons
- **attribute-based-device-configuration**: Provides core logic for evaluating device states based on attribute combinations.
- **multi-select-mr07-r13**: Suggests handling current device states (already on/off) as part of configuration.

## Execution Checklist
1. **Analyze Booking Attributes**:
   - Breakout groups: true
   - Presentation: true
   - Remote attendees: true
   - Training: false
   - Large meeting: false

2. **Apply Attribute-Based Rules**:
   - From **multi-select-mr07-r05**: When breakout_groups and remote_attendees are true, devices **d**, **e**, and **f** should be on, while **c** should be off.
     - Current state: **c** is on (needs to be turned off), **e** is off (needs to be turned on).
   - From **multi-select-mr07-r02**: When breakout_groups is true, devices **e** and **f** must be on, and **a** and **x** must be off.
     - Current state: **a** is on (may conflict if **x** is not required; check if **a** is needed for presentation).

3. **Adjust Devices**:
   - Turn **c** off (if not required by other rules).
   - Turn **e** on (required by breakout_groups + remote_attendees).
   - Verify **a** is on for presentation (initially on, no action needed unless conflicting rules apply).

4. **Verify Final Configuration**:
   - Ensure all required devices are on (a, b, d, e, f).
   - Ensure non-required devices are off (c, x, y).
   - Call `ready()` only when all conditions are met.

## Cautions
- Device-specific policy rules are not explicitly provided in the context.
- Must account for limited call budget (12 attempts).
- Requires careful tracking of device states to avoid redundant operations.
- If **a** is required for presentation, ensure it remains on even if other rules suggest turning it off.
- If **x** is not mentioned in the initial on-list, assume it is off unless evidence suggests otherwise.

Current observations and environment feedback always override this skill.