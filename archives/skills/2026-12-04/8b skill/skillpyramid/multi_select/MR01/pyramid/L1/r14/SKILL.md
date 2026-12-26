---
name: multi-select-mr01-r14
description: |
  Skill: Device Configuration for Training and Large Meetings with Reuse
---

[reuse skill: attribute-driven-device-configuration | when: training and large_meeting | provides: attribute-driven device configuration]

**Purpose**  
Configure devices for training and large meetings using attribute-driven rules, with reuse of shared configuration logic.

**When to Use**  
- When booking attributes indicate a training session with a large meeting  
- When devices need conditional activation/deactivation based on attributes  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `training`, `large_meeting`, `remote_attendees`, `breakout_groups`  

**Workflow**  
1. **Reuse Shared Configuration:**  
   [reuse skill: attribute-driven-device-configuration | when: training and large_meeting | provides: attribute-driven device configuration]  
   - Apply general attribute-driven device configuration using the shared skill.  

2. **Handle Specific Device a:**  
   - If `training` is true and `large_meeting` is true, ensure device `a` is **on** (or off, based on unresolved ambiguity).  
   - If other conditions apply, adjust device `a` as needed.  

**Verification**  
- Confirm device states match policy rules for active attributes.  
- Ensure device `a` is configured according to specific requirements.  

**Constraints / Guardrails**  
- Relies on the shared skill for general configuration.  
- Specific device `a` handling may require additional rules.  

**Output**  
- Updated device states compliant with training and large_meeting attributes, including device `a`.
