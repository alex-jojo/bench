---
name: multi-select-mr02-r19
description: |
  Device Requirements for Training Sessions with Reused Attribute Logic
---

# Device Requirements for Training Sessions  

## Purpose  
Provision training-specific device requirements while reusing standardized attribute-based device enablement logic.  

## When to Use  
For training sessions requiring:  
- Video conferencing (remote_attendees)  
- Presentations (presentation)  
- Breakout groups (breakout_groups)  
- Large group indicators (large_meeting)  

## Inputs / Expected Context  
- Task attributes: `remote_attendees`, `presentation`, `large_meeting`, `breakout_groups`  
- Training-specific context (e.g., audio requirements, lighting needs)  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: attribute conditions met | provides: device enablement based on remote_attendees/presentation/large_meeting/breakout_groups]  
2. Verify training-specific requirements (e.g., lectern amplification for audio, main lighting for visibility) are addressed separately.  

## Verification  
- Confirm devices d, c, b, f are enabled per attribute conditions (via reuse skill).  
- Ensure training-specific devices (e.g., e, a) are enabled if required by session type.  

## Constraints / Guardrails  
- Does not automatically enable training-specific devices (e.g., e, a) unless explicitly required.  
- Door occupancy sign (b) may not be universally required (see unresolved cases).  

## Output  
A complete list of enabled devices including:  
- Attribute-driven devices (d, c, b, f)  
- Training-specific devices (if explicitly enabled)
