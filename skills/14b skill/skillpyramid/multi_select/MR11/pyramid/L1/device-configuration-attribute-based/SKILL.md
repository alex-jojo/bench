---
name: device-configuration-attribute-based
description: |
  Configure room devices based on session attributes with attribute-specific activation rules.
---

# Device Configuration Based on Session Attributes  

## Purpose  
Determine which devices to enable by evaluating session attributes (presentation, remote_attendees, large_meeting, breakout_groups, training) and applying attribute-specific device activation rules.  

## When to Use  
When setting up a room for a session with defined attributes (e.g., training, remote attendees, large group).  

## Inputs / Expected Context  
- Session attributes: presentation, remote_attendees, large_meeting, breakout_groups, training.  
- Device catalog: {"a":"Main lighting","b":"Door occupancy sign","c":"Projector","d":"Video conferencing terminal","e":"Lectern amplification","f":"Shared whiteboard link","x":"Background music","y":"Decorative lights"}.  

## Workflow  
1. Evaluate session attributes (presentation, remote_attendees, large_meeting, breakout_groups, training).  
2. For each attribute that is true, enable the corresponding devices per the policy:  
   - presentation → enable projector (c) and lectern amplification (e).  
   - remote_attendees → enable video conferencing terminal (d).  
   - large_meeting → enable main lighting (a) and door occupancy sign (b).  
   - breakout_groups → enable shared whiteboard link (f).  
   - training → enable main lighting (a) and door occupancy sign (b) if large_meeting is true.  
3. Confirm no devices are enabled based on assumptions about device names (e.g., "lighting" ≠ automatic requirement).  
4. Use `ready()` to submit the final on-list.  

## Verification  
- Confirm the on-list contains exactly the required devices based on the session attributes.  
- Missing or extra devices cause failure.  

## Constraints / Guardrails  
- Do not assume device necessity based on device names (e.g., "main lighting" is not automatically required).  
- Attribute-specific rules may override general assumptions (e.g., large_meeting triggers lighting/occupancy sign even if not explicitly named).  

## Output  
A finalized list of enabled devices that matches the required configuration for the session attributes.
