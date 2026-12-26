---
name: multi-select-mr02-r07
description: |
  Room setup with attribute-based device delegation
---

# Room Setup with Attribute-Based Device Delegation

## Purpose  
Configure room devices based on meeting attributes, delegating core device enables to a shared skill while handling presentation-specific requirements.

## When to Use  
For meetings with attributes like `remote_attendees`, `presentation`, `large_meeting`, or `breakout_groups` requiring specific device configurations.

## Inputs / Expected Context  
- Meeting attributes: `remote_attendees`, `presentation`, `large_meeting`, `breakout_groups`  
- Presentation-specific requirements (e.g., lectern amplification)  
- Optional main lighting configuration  

## Workflow  
1. [reuse skill: enable-device-when-attribute | when: attribute conditions met | provides: device enablement for d, c, b, f]  
2. If `presentation` is true, enable device e (Lectern amplification)  
3. If main lighting is required (context-dependent), enable device a (Main lighting)  

## Verification  
- Confirm devices d, c, b, f match attribute conditions via shared skill  
- Verify device e is enabled if `presentation` is true  
- Ensure main lighting (a) is configured according to context  

## Constraints / Guardrails  
- Delegates core device enables (d, c, b, f) to shared skill  
- Requires explicit handling of presentation-specific devices (e)  
- Main lighting (a) configuration depends on contextual evidence  
- This skill does not implement device enablement logic for d, c, b, f directly  

## Output  
Complete device configuration including attribute-driven enables and presentation-specific requirements
