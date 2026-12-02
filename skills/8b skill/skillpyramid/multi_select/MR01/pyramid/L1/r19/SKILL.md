---
name: multi-select-mr01-r19
description: |
  Skill for training sessions with breakout groups using attribute-driven configuration
---

### Skill: Device Configuration for Training Sessions with Breakout Groups  
**Purpose**  
Configure room devices for training sessions with breakout groups by leveraging attribute-driven logic and applying task-specific device exclusions.  

**When to Use**  
- When booking attributes include `training` and/or `breakout_groups`  
- When explicit device deactivation (e.g., f/y) is required beyond shared policy  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: training, breakout_groups, large_meeting, remote_attendees, presentation  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: training or breakout_groups are true | provides: attribute-driven device configuration]  
2. After applying shared configuration, explicitly disable devices 'd' and 'f' (if initially on) as they are not required for this setup.  
3. Verify device 'x' remains on for large meetings.  
4. Handle unresolved devices 'b' and 'y' based on additional context (e.g., presentation, remote attendees).  

**Verification**  
- Confirm devices 'a', 'c', 'e' are on for training/breakout_groups  
- Ensure 'd' and 'f' are explicitly disabled  
- Validate 'x' remains on for large meetings  
- Check for conflicts between attributes (e.g., breakout_groups vs. training)  

**Constraints / Guardrails**  
- Relies on `attribute-driven-device-configuration` for core logic  
- Cannot resolve conflicts between overlapping attributes  
- Explicitly disables 'd' and 'f' per task-specific rules  
- Preserves unresolved device handling for presentation/remote_attendees  

**Output**  
- Updated device states compliant with training, breakout_groups, and explicit deactivation rules
