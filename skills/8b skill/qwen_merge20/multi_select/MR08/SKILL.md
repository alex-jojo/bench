

# Device Requirements for Meeting Setup  

## Application Procedure  
1. **Check attributes**: Determine the values of `training`, `remote_attendees`, `presentation`, `large_meeting`, and `breakout_groups`.  
2. **Enable devices based on rules**:  
   - **Video Conferencing Terminal (d)**: Required if `remote_attendees = true` **or** `training = true`.  
   - **Main Lighting (a)**: Required if `training = true` **or** `large_meeting = true`.  
   - **Door Occupancy Sign (b)**: Required if `large_meeting = true` **or** `remote_attendees = true`.  
   - **Projector (c)**: Required if `presentation = true`.  
   - **Lectern Amplification (e)**: Required if `training = true` **or** `presentation = true`.  
   - **Shared Whiteboard Link (f)**: Required if `breakout_groups = true`.  
3. **Confirm readiness**: Call `ready()` once all required devices are enabled.  
4. **Validate**: Ensure the final on-list matches the required devices.  

## Conditional Rules  
- **Training (training = true)**:  
  - Enable **e (Lectern Amplification)**.  
  - Enable **a (Main Lighting)**.  
  - If `remote_attendees = true`, enable **d (Video Conferencing Terminal)**.  
  - If `presentation = true`, enable **c (Projector)**.  
  - If `breakout_groups = true`, enable **f (Shared Whiteboard Link)**.  

- **Remote Attendees (remote_attendees = true)**:  
  - Enable **d (Video Conferencing Terminal)**.  
  - If `training = true`, enable **a (Main Lighting)** and **b (Door Occupancy Sign)**.  

- **Presentation (presentation = true)**:  
  - Enable **c (Projector)**.  
  - Enable **e (Lectern Amplification)**.  
  - If `training = true`, enable **a (Main Lighting)** and **b (Door Occupancy Sign)**.  

- **Large Meeting (large_meeting = true)**:  
  - Enable **a (Main Lighting)**.  
  - Enable **b (Door Occupancy Sign)**.  
  - If `training = true`, enable **e (Lectern Amplification)**.  

- **Breakout Groups (breakout_groups = true)**:  
  - Enable **f (Shared Whiteboard Link)**.  
  - If `training = true`, enable **a (Main Lighting)** and **b (Door Occupancy Sign)**.  

## Unresolved Cases  
1. **Main Lighting (a)**:  
   - Conflicting evidence suggests it may be required for `training = true` (R01, R12) or always on (R03, R15).  
   - No clear rule ties it to `large_meeting = true` alone.  

2. **Video Conferencing Terminal (d)**:  
   - Enabled in `training = true` cases even when `remote_attendees = false` (R03, R12), but task failure suggests it may be unnecessary in such scenarios.  
   - Required if `remote_attendees = true` (R02, R07).  

3. **Door Occupancy Sign (b)**:  
   - Enabled for `large_meeting = true` (R04, R10) and `remote_attendees = true` (R07, R14).  
   - No explicit rule confirms its necessity for `training = true` alone.  

4. **Lectern Amplification (e)**:  
   - Required for `training = true` (R01, R12) and `presentation = true` (R10, R12).  
   - No evidence confirms it is required for `large_meeting = true` alone.  

5. **Projector (c)**:  
   - Required for `presentation = true` (R04, R12), but excluded in `training = true` cases with `remote_attendees = false` (R03, R12).  

6. **Shared Whiteboard Link (f)**:  
   - Required for `breakout_groups = true` (R05, R16).  
   - No evidence confirms it is required for `training = true` alone.  

7. **Background Music (x) and Decorative Lights (y)**:  
   - Excluded in all tested scenarios. No attribute explicitly ties them to device requirements.  

## Notes  
- **Excluded Devices**: `x` (Background Music) and `y` (Decorative Lights) are not required under any tested conditions.  
- **Policy Exceptions**: The fixed setup policy may override intuitive expectations (e.g., enabling `d` for training without remote attendees).  
- **Task Failure**: A failed submission indicates the on-list contains incorrect devices, but does not confirm the necessity of excluded devices.  

---  
This skill synthesizes evidence from all sources, prioritizing rules with direct attribute ties while noting unresolved conflicts. It assumes `training = true` and `remote_attendees = true` based on the instance's context (MR08).