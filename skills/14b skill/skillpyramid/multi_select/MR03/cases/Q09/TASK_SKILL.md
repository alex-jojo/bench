# Device Configuration for Large Meeting with Training  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Configure devices for a large meeting with training by applying policy rules derived from booking attributes (`large_meeting = true`, `training = true`).  

## Possible Strategies  
1. **Evaluate attribute combinations** (`large_meeting`, `training`) to determine required device states.  
2. **Adjust devices incrementally** using `set_device()` based on historical patterns (e.g., `a`, `b`, `d` on; `y` off).  
3. **Confirm readiness** with `ready()` only when all required devices are on and others are off.  

## Retrieved Lessons  
- **device-configuration-booking-attributes**: Use attribute-driven rules to determine device states (e.g., `a`, `b`, `d` on for `training` and `large_meeting`).  
- **multi-select-mr03-r04**: When `training` and `large_meeting` are true, `a`, `b`, `d` must be on; `y` must be off.  

## Execution Checklist  
1. **Check current on-list**: `[c, e, f, y]` (initial state).  
2. **Turn off non-required devices**:  
   - `c`: Not required for `large_meeting` and `training` (historical data suggests it is not required).  
   - `y`: Must be off per `multi-select-mr03-r04`.  
3. **Turn on required devices**:  
   - `a`, `b`, `d`: Required for `large_meeting` and `training` (per `multi-select-mr03-r04`).  
4. **Preserve baseline devices**:  
   - `e`, `f`: Likely required as they were preserved in `multi-select-mr03-r04`.  
5. **Call `ready()`** when all required devices are on and others are off.  

## Cautions  
- **Attribute overlap**: Ensure rules for `large_meeting` and `training` do not conflict with other attributes (e.g., `breakout_groups`).  
- **Device ambiguity**: `e` and `f` may be baseline devices, but their status should be validated against additional historical data.  
- **Incremental adjustments**: Use one `set_device()` call at a time and verify the updated on-list to avoid errors.  

Current observations and environment feedback always override this skill.