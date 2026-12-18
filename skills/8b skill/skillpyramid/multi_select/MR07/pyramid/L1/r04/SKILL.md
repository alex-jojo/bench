---
name: multi-select-mr07-r04
description: |
  Provisional Skill: Device Requirements for Training with Remote Attendees and Breakout Groups
---

### Provisional Skill: Device Requirements for Training with Remote Attendees and Breakout Groups

**Purpose**  
Determine device requirements for training sessions with remote attendees and breakout groups by reusing attribute-to-device mappings.

**When to Use**  
When configuring devices for a training session that includes remote attendees and breakout groups.

**Inputs / Expected Context**  
- `remote_attendees`: Boolean indicating remote attendance  
- `breakout_groups`: Boolean indicating group splitting  
- `training`: Boolean indicating training session  

**Workflow**  
1. **Check if `training` is true** to ensure audio/visual support.  
2. **Reuse attribute-to-device mappings** to enable required devices:  
   ```text  
   [reuse skill: attribute-to-device-mappings | when: training = true | provides: device requirements]  
   ```  
3. **Verify final device list** matches the required configuration.  

**Verification**  
Confirm devices are enabled based on attribute values through observation rewards and final `ready()` success.  

**Constraints / Guardrails**  
- Only enables devices specified in the attribute-to-device mappings.  
- Does not include non-essential devices like `b`, `e`, `x`, or `y` unless explicitly required by attributes.  

**Output**  
Mapped device IDs (`a`, `b`, `c`, `d`, `e`, `f`) based on attribute values.
