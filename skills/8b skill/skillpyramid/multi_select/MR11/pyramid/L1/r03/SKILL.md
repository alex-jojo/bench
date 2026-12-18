---
name: multi-select-mr11-r03
description: |
  Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations using shared device enablement
---

### Skill: Device Requirements for Large Meetings with Remote Attendees and Presentations

**Purpose**  
Activates devices based on meeting attributes using a shared atomic capability for attribute-to-device mapping.

**When to Use**  
- When configuring rooms for large meetings with remote attendees, presentations, and breakout groups.  
- When reusing the core attribute-based device enablement logic for specific attribute combinations.

**Inputs / Expected Context**  
- Boolean attributes: `large_meeting`, `remote_attendees`, `presentation`, `breakout_groups`.  
- No additional context required beyond attribute values.

**Workflow**  
1. **Reuse shared logic**:  
   ```text
   [reuse skill: device-enablement-by-attribute | when: large_meeting, remote_attendees, presentation, breakout_groups | provides: device activation for meeting attributes]
   ```  
   This delegates to the shared skill to activate devices based on the specified attributes.  

**Verification**  
- Confirm devices are enabled exactly when their corresponding attributes are true.  
- Ensure no extraneous devices (e.g., `a`) are activated, as evidenced by historical failure cases.  

**Constraints / Guardrails**  
- Relies on the shared skill's atomic logic for device activation.  
- Does not handle venue-specific policies or unlisted devices.  
- Fails if attributes are undefined or conflicting.  

**Output**  
- A list of enabled devices matching the required attribute conditions, excluding unnecessary devices like `a` based on historical evidence.
