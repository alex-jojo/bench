---
name: multi-select-mr07-r03
description: |
  Device Configuration for Large Meetings with Breakout Groups using shared activation
---

### Device Configuration for Large Meetings with Breakout Groups

**Purpose**  
Configures devices for large meetings with breakout groups by delegating core activation of devices 'a' and 'b' to a reusable skill and explicitly managing additional device states.

**When to Use**  
This rule applies when `large_meeting` is true and `breakout_groups` is true. It activates devices 'a' and 'b' via delegation and manages states for 'e', 'y', and 'f'.

**Inputs / Expected Context**  
- Booking attributes: `large_meeting: true`, `breakout_groups: true`  
- Initial device states may vary, but `e` and `y` are expected to be on by default.

**Workflow**  
1. Check if `large_meeting` is true and `breakout_groups` is true.  
2. [reuse skill: enable-devices-a-b-for-breakout-groups | when: breakout_groups is true | provides: enables a and b]  
3. Turn off devices `e` and `y` if they are on.  
4. Leave device `f` unchanged unless explicitly required by other rules.  

**Verification**  
- Confirm devices `a` and `b` are on (via delegated operation).  
- Ensure devices `e` and `y` are off.  
- Verify device `f` matches the target state as defined by broader policies.  

**Constraints / Guardrails**  
- Delegates activation of `a` and `b` to a narrower skill and does not override its requirements.  
- Explicitly controls `e` and `y` states but leaves `f` to broader rules.  
- Does not handle device states for attributes like `training` or `remote_attendees`.  

**Output**  
- Devices `a` and `b` are on.  
- Devices `e` and `y` are off.  
- Device `f` remains in its target state as defined by higher-level policies.
