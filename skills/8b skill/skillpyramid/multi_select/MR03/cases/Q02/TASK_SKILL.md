# Room Setup by Attributes  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Configure room devices according to booking attributes like presentation, training, and group size, ensuring all required devices are on and others are off.  

## Possible Strategies  
1. Use booking attributes to determine target device states using the fixed setup policy.  
2. Compare current device states with target states.  
3. Adjust switches one at a time using `set_device`.  
4. Call `ready()` when all required devices are on and others are off.  

## Retrieved Lessons  
- **device-configuration-by-attributes**: Use explicit rules for device states based on attributes like `presentation`, `large_meeting`, and `breakout_groups`. Prioritize `large_meeting` over other attributes when conflicts arise.  

## Execution Checklist  
1. **Check Device 'c'**:  
   - **Rule**: On if `presentation` is true.  
   - **Current State**: Off (not in initial on-list).  
   - **Action**: Call `set_device('c', true)`.  

2. **Check Device 'd'**:  
   - **Rule**: On if `breakout_groups` is true **and** `large_meeting` is false.  
   - **Current State**: On (initially on).  
   - **Action**: Call `set_device('d', false)`.  

3. **Check Device 'e'**:  
   - **Rule**: On if `breakout_groups` or `large_meeting` is true.  
   - **Current State**: On (initially on).  
   - **Action**: Call `set_device('e', false)`.  

4. **Check Device 'x'**:  
   - **Rule**: Off if `remote_attendees` or `large_meeting` is true.  
   - **Current State**: Off (not in initial on-list).  
   - **Action**: Call `set_device('x', true)`.  

5. **Check Device 'y'**:  
   - **Rule**: Off if `remote_attendees` or `large_meeting` is true.  
   - **Current State**: Off (not in initial on-list).  
   - **Action**: Call `set_device('y', true)`.  

6. **Final Step**:  
   - **Action**: Call `ready()` to confirm the room is set up.  

## Cautions  
- Ensure no device is left in an incorrect state (e.g., `y` must be on for large meetings).  
- If all switches start correct, `ready()` can be called immediately.  
- Conflicts between attributes (e.g., `large_meeting` vs. `remote_attendees`) must follow the prioritization rule in the policy.  
Current observations and environment feedback always override this skill.