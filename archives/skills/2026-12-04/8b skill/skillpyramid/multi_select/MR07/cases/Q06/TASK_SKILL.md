# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for breakout groups and remote attendees by ensuring required devices are on and others are off based on the booking attributes.

## Possible Strategies
1. Ensure devices **a** and **b** are on for breakout groups.
2. Activate devices required for remote attendees (e.g., **d**, **e**, **f**).
3. Turn off conflicting devices (e.g., **c**) if necessary.
4. Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Enable Devices A and B for Breakout Groups**: Ensures **a** and **b** are on when `breakout_groups: true` (from `enable-devices-a-b-breakout-groups`).
- **Remote Attendee Requirements**: Devices **d**, **e**, and **f** must be on when `remote_attendees: true` (from `multi-select-mr07-r05`).
- **Conflict Resolution**: Device **c** must be off when `breakout_groups: true` (from `multi-select-mr07-r05`).

## Execution Checklist
1. **Verify Breakout Groups**:  
   - If `breakout_groups: true`, ensure **a** and **b** are on.  
     - Use `set_device("a", true)` if **a** is off.  
     - Use `set_device("b", true)` if **b** is off.  

2. **Handle Remote Attendees**:  
   - If `remote_attendees: true`, ensure **d**, **e**, and **f** are on.  
     - Use `set_device("d", true)` if **d** is off.  
     - Use `set_device("e", true)` if **e** is off.  
     - Use `set_device("f", true)` if **f** is off.  

3. **Disable Conflicting Devices**:  
   - If `breakout_groups: true`, ensure **c** is off.  
     - Use `set_device("c", false)` if **c** is on.  

4. **Final Confirmation**:  
   - Call `ready()` only if all required devices are on and others are off.  
   - Reserve one call to finish.  

## Cautions
- **Device Catalog Assumptions**: Assumes devices **a**, **b**, **c**, **d**, **e**, **f** exist in the catalog.  
- **Policy Overrides**: If other attributes (e.g., `training`, `large_meeting`) apply, adjust based on their specific rules.  
- **Initial State**: The initial observation (`a`, `x` on) may already satisfy some requirements but must be validated against the policy.  
- **Remote Attendees**: If `remote_attendees: true` but `large_meeting: false`, ensure **d**, **e**, **f** are on without conflicting with other rules.  

Current observations and environment feedback always override this skill.