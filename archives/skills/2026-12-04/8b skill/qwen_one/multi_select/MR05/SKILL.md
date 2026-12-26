

### Skill: Room Setup Based on Booking Attributes

#### **Supported Rules**
1. **Breakout Groups (true)**  
   - **Required Devices**: `a`, `b` must be **on**.  
   - **Unresolved**: If other attributes (e.g., `training`, `large_meeting`) are also true, additional devices may be required.  

2. **Training (true)**  
   - **Required Device**: `e` must be **on**.  
   - **Unresolved**: Conflicts arise if `presentation` or `large_meeting` also require `e` (e.g., R04).  

3. **Large Meeting (true)**  
   - **Required Devices**: `a`, `b`, `c`, `d`, `f` must be **on**.  
   - **Unresolved**: If `breakout_groups` is false, `d` and `f` may be adjusted (e.g., R09).  

4. **Remote Attendees (true)**  
   - **Required Devices**: `d`, `f` must be **on**.  
   - **Unresolved**: Conflicts with `large_meeting` (e.g., R05).  

5. **Presentation (true)**  
   - **Required Devices**: `a`, `b`, `c` must be **on**.  
   - **Unresolved**: Conflicts with `training` (e.g., R12).  

#### **Applicability**
- **Priority**: Attributes with more specific requirements (e.g., `large_meeting`) override general ones (e.g., `training`).  
- **Conflict Resolution**: If multiple rules apply, prioritize `large_meeting` > `presentation` > `training` > `remote_attendees` > `breakout_groups`.  

#### **Unresolved Cases**
- **R02**: Training and breakout groups true, but `a` was turned off (failed).  
- **R06**: Remote attendees and large meeting true, but `x` was turned on (failed).  
- **R10**: Training, presentation, and breakout groups true, but `x` was left on (failed).  

#### **Evidence**
- **Success Cases**: R01 (breakout_groups), R04 (training + breakout), R05 (remote_attendees + large_meeting), R09 (presentation + large_meeting), R12 (presentation + training), R13 (presentation + training + breakout), R16 (presentation + remote_attendees), R17 (presentation + remote_attendees + large_meeting).  
- **Failure Cases**: R02 (training + breakout), R06 (remote_attendees + large_meeting), R10 (presentation + training + breakout).  

#### **Action Plan**
1. Turn on required devices based on active attributes.  
2. Turn off devices not in the final on-list (e.g., `d`, `x`, `y`).  
3. Use `ready()` only after all required devices are on and others are off.  

This skill balances attribute-specific rules with observed patterns, resolving conflicts by prioritizing larger-scale requirements (e.g., `large_meeting`). Unresolved cases highlight the need for further refinement in overlapping attribute scenarios.