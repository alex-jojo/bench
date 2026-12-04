---
name: conditional-device-configuration
description: |
  Abstract skill for configuring room devices based on booking attributes
---

### Conditional Device Configuration  

**Purpose**  
Determine which devices to activate or deactivate based on the combination of booking attributes (e.g., breakout_groups, training, remote_attendees, large_meeting, presentation) to meet room setup policies.  

**When to Use**  
When a room booking specifies attributes that influence device requirements (e.g., breakout_groups = true, remote_attendees = true).  

**Inputs / Expected Context**  
- Current booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)  
- Initial device states (on/off list)  
- Room setup policy (devices may depend on up to two attributes)  

**Workflow**  
1. **Assess booking attributes** to identify which conditions are active (e.g., breakout_groups = true, training = true).  
2. **Apply attribute-specific rules** to determine required device states:  
   - For each active attribute, consult lower-level skills to identify required device on/off states.  
   - Prioritize rules for attributes that are explicitly true (e.g., breakout_groups = true overrides default states).  
3. **Adjust devices** to match the target state derived from attribute rules.  
4. **Verify completion** by ensuring all required devices are on and others are off, then call `ready()`.  

**Verification**  
- All devices required by active booking attributes are on.  
- All devices not required by active attributes are off.  
- `ready()` is called only when the target state is fully achieved.  

**Constraints / Guardrails**  
- Device configurations depend on up to two attributes (e.g., breakout_groups + training).  
- Rules for specific attribute combinations are defined in lower-level skills (e.g., multi-select-mr12-r01 for breakout_groups = true).  
- Conflicts between attributes (e.g., breakout_groups = true and remote_attendees = true) are resolved by prioritizing attribute-specific rules.  

**Output**  
- Final device state matching the booking attributes and room setup policy.  
- `ready()` call confirming the room is set for the session.
