---
name: device-configuration-policy
description: |
  Unified policy for configuring devices based on booking attributes
---

### Skill: Device Configuration Policy Based on Booking Attributes

**Purpose**  
Automatically configure room devices according to booking attributes using a fixed policy that maps attributes to device states.

**When to Use**  
When setting up a room for a booking with defined attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`). Applies to all room configuration tasks.

**Inputs / Expected Context**  
- Booking attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`  
- Device catalog: IDs for all room devices (e.g., `a`, `b`, `c`, `d`, `x`, `y`, `e`, `f`)  
- Initial device states from observation  

**Workflow**  
1. **Attribute Evaluation**: Check each booking attribute to determine required device states.  
2. **Device Mapping**: Apply the following rules based on attribute values:  
   - `training = true` → `a`, `b`, `c` must be **on**  
   - `breakout_groups = true` → `d`, `x` must be **off**; `f`, `y` must be **on**  
   - `large_meeting = true` → `e` must be **on**  
   - `presentation = true` → `x` must be **on**  
   - `remote_attendees = true` → `f`, `y` must be **on**  
3. **State Enforcement**: Toggle devices to match target states (on/off).  
4. **Final Check**: Call `ready()` only when all required devices are on and others are off.  

**Verification**  
- Confirm all required devices are on (as per attribute rules).  
- Ensure non-required devices are off unless explicitly allowed by another attribute.  
- Validate final device list matches the target state derived from booking attributes.  

**Constraints / Guardrails**  
- No device is required by default; all must be explicitly governed by attributes.  
- Overlapping attribute rules (e.g., `training` and `breakout_groups`) must be resolved by prioritizing explicit attribute-override rules.  
- Device catalog IDs must align with the system's device definitions.  

**Output**  
- Final device list with all required devices on and others off, matching the booking attributes.  
- `ready()` call confirming successful configuration.
