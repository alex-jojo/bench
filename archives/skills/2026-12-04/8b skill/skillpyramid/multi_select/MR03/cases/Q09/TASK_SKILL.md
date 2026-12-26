# Configure Room by Attributes  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Configure room devices according to booking attributes (training, large_meeting, etc.) and initial observation, ensuring all required devices are on and others are off.  

## Possible Strategies  
1. Evaluate device requirements based on `training`, `large_meeting`, and other attributes.  
2. Compare with initial device states (`on` list).  
3. Adjust switches one at a time using `set_device`.  
4. Confirm readiness with `ready()` when all requirements are met.  

## Retrieved Lessons  
- **device-configuration-by-attributes**:  
  - Device 'a' is always on for large meetings.  
  - Device 'b' is always on for training.  
  - Device 'y' must be off for large meetings.  

## Execution Checklist  
- **Check device 'a'**: Must be on (large_meeting is true). If off, call `set_device('a', true)`.  
- **Check device 'b'**: Must be on (training is true). If off, call `set_device('b', true)`.  
- **Check device 'y'**: Must be off (large_meeting is true). If on, call `set_device('y', false)`.  
- **Verify other devices**:  
  - 'c' (already on): No action needed (training is true).  
  - 'e' (already on): No action needed (large_meeting is true).  
  - 'f' (already on): No action needed (training is true).  
- **Call `ready()`** only after all required devices are on and others are off.  

## Cautions  
- Prioritize `large_meeting` over `remote_attendees` for conflicting rules (e.g., device 'y').  
- Do not modify always-on devices ('a' and 'b') unless explicitly required.  
- If all switches start correct, call `ready()` immediately.  
- Reserve one call to finish (e.g., `ready()`) and avoid redundant toggles.  

Current observations and environment feedback always override this skill.