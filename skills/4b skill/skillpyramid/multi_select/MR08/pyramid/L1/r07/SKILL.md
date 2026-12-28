---
name: multi-select-mr08-r07
description: |
  **Provisional Skill:** For a meeting with `remote_attendees` true, `large_meeting` true, and `presentation` false, this skill delegates device selection to the attribute-to-device-mapping framework.
---

# Attribute-to-Device Mapping for Specific Meeting Configuration

## Purpose  
This skill delegates device selection to the attribute-to-device-mapping framework for meetings with `remote_attendees` true, `large_meeting` true, and `presentation` false.

## When to Use  
- When a meeting has `remote_attendees` true, `large_meeting` true, and `presentation` false.  
- When specific attribute combinations require device selection based on the shared mapping logic.

## Inputs / Expected Context  
- **remote_attendees**: Boolean (true/false).  
- **large_meeting**: Boolean (true/false).  
- **presentation**: Boolean (true/false).  
- **training**: Boolean (true/false).  
- **breakout_groups**: Boolean (true/false).  

## Workflow  
[reuse skill: attribute-to-device-mapping | when: remote_attendees true and large_meeting true and presentation false | provides: device selection based on attributes]  

## Verification  
- Confirm the on-list matches exactly the devices required by the attributes.  
- Reject any untested additions (e.g., door occupancy sign (b)) unless explicitly justified by policy.  

## Constraints / Guardrails  
- Devices are enabled only if directly tied to attributes.  
- Untested devices (e.g., door occupancy sign (b)) are excluded unless policy-specific.  
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.  

## Output  
A list of devices enabled based on the five attributes, ensuring no extras or untested additions.
