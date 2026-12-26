---
name: multi-select-mr01-r11
description: |
  Skill for configuring devices when remote_attendees and large_meeting attributes are true
---

**Skill: Device Configuration for Remote Large Meetings**

**Applicability**  
When `remote_attendees` is true and `large_meeting` is true, this skill configures devices using the shared attribute-driven configuration logic.

**Inputs / Expected Context**  
- Booking attributes: `remote_attendees`, `large_meeting`  
- Current device states (on-list)  

**Workflow**  
1. [reuse skill: attribute-driven-device-configuration | when: remote_attendees is true and large_meeting is true | provides: attribute-driven device states]  
2. Confirm devices `b`, `d`, and `e` are on (as required by the policy for remote large meetings).  

**Verification**  
- Ensure devices `b`, `d`, and `e` are on.  
- Validate no conflicting states from overlapping attributes.  

**Constraints / Guardrails**  
- Does not handle device-specific overrides like `presentation` or `training`.  
- Assumes shared skill handles base configuration; retains specific validation for `b`, `d`, and `e`.  

**Output**  
- Updated device states compliant with remote_attendees and large_meeting requirements.
