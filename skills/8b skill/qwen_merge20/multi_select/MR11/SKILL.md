

# Device Configuration Skill for Meeting Booking

## Application Procedure
1. **Check attributes**: Evaluate `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Enable required devices** based on conditional rules, one at a time.
3. **Confirm readiness**: Call `ready()` once all required devices are enabled.

## Conditional Rules
- **Main lighting (a)**:  
  - Required if `large_meeting = true` or `training = true`.  
  - **Evidence**: Enabled in R01, R04, R19, and R18 (confirmed by rewards).  

- **Door occupancy sign (b)**:  
  - Required if `large_meeting = true` or `remote_attendees = true`.  
  - **Evidence**: Enabled in R01, R03, R18, and R19 (confirmed by rewards).  

- **Projector (c)**:  
  - Required if `presentation = true`.  
  - **Evidence**: Enabled in R01, R02, R04, and R13 (confirmed by rewards).  

- **Video conferencing terminal (d)**:  
  - Required if `remote_attendees = true`.  
  - **Evidence**: Enabled in R02, R03, R05, and R18 (confirmed by rewards).  

- **Lectern amplification (e)**:  
  - Required if `presentation = true`.  
  - **Unresolved**: May be required for `training = true` when `presentation = false` (e.g., R19). However, R19’s reward of 0 for enabling `e` suggests it is **not required** for training without a presentation.  

- **Shared whiteboard link (f)**:  
  - Required if `breakout_groups = true`.  
  - **Evidence**: Enabled in R03, R05, R10, and R12 (confirmed by rewards).  

- **Background music (x)** and **Decorative lights (y)**:  
  - **Never required** in any observed case.  
  - **Evidence**: Enabled in R01 and R19 but earned 0 reward, confirming they are unnecessary.  

## Unresolved Cases
- **Lectern amplification (e)**:  
  - Required for `presentation = true` (confirmed by R15 and R17).  
  - **Unresolved**: Whether it is required for `training = true` when `presentation = false` (e.g., R19).  
  - **Evidence**: R19’s reward of 0 for enabling `e` suggests it is **not required** for training without a presentation.  

- **Shared whiteboard link (f)**:  
  - Required for `breakout_groups = true` (confirmed by R05).  
  - **Unresolved**: Could it be required for `training = true` when `breakout_groups = false` (e.g., R20)?  
  - **Evidence**: R20’s task failure due to enabling `f` (reward 0) suggests it is **not required** for training without breakout groups.  

## Policy Notes
- **Device exclusions**:  
  - `x` (background music) and `y` (decorative lights) are **never required**.  
  - `c` (projector) and `d` (video conferencing terminal) are **not required** for training without a presentation or remote attendees.  
- **Conflict resolution**:  
  - Overlapping rules (e.g., `a` for `training` and `large_meeting`) are resolved by prioritizing explicit evidence from trajectories.  
  - Devices not tied to attributes (e.g., `b` for `remote_attendees`) are included based on observed rewards.  

## Example Scenarios
- **Training with remote attendees and presentation**:  
  - Required: `a`, `b`, `c`, `d`, `e`.  
- **Large meeting with breakout groups**:  
  - Required: `a`, `b`, `f`.  
- **Small group training with breakout groups**:  
  - Required: `a`, `b`, `f`.  

## Final Notes
- Always enable devices one at a time and verify rewards.  
- A failed submission indicates an **extra or missing device** for the observed case.  
- Use `ready()` only after confirming all required devices are enabled.