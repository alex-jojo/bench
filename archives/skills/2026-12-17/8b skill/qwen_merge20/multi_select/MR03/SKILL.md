

```markdown
# Device Requirements Skill for Meeting Booking

## Application Procedure
1. **Check Attributes**: Evaluate the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Enable Devices**: Activate each required device one at a time using `enable_device(device)`. Confirm each step by observing the reward (1 for correct, 0 for incorrect).
3. **Final Check**: Call `ready()` once all required devices are enabled. Ensure the final on-list matches the required devices exactly.

## Conditional Rules
- **Main lighting (a)**:  
  - Required if `large_meeting = true` **or** `training = true`.  
  - Always required for large meetings (policy-based).  

- **Door occupancy sign (b)**:  
  - Required if `large_meeting = true` **or** `training = true`.  
  - **Unresolved**: May be required for other scenarios (e.g., training sessions), but no explicit rule confirms this.  

- **Projector (c)**:  
  - Required if `presentation = true`.  
  - **Excluded**: Not required if `presentation = false` (e.g., R02, R07).  

- **Video conferencing terminal (d)**:  
  - Required if `remote_attendees = true`.  
  - **Unresolved**: Enabled in R16 despite `remote_attendees = false`, suggesting possible policy exceptions for training sessions.  

- **Lectern amplification (e)**:  
  - Required if `presentation = true` **or** `training = true`.  
  - **Excluded**: Not required if `presentation = false` and `training = false` (e.g., R08).  

- **Shared whiteboard link (f)**:  
  - Required if `breakout_groups = true`.  
  - **Excluded**: Not required if `breakout_groups = false` (e.g., R01, R02).  

## Unresolved Cases
1. **Door occupancy sign (b)**:  
   - May be required for `training = true` or `large_meeting = true`, but no explicit rule confirms this.  
   - Could be optional in some configurations (e.g., R02, R07).  

2. **Video conferencing terminal (d)**:  
   - Enabled in R16 despite `remote_attendees = false`, suggesting possible exceptions for training sessions.  
   - Policy may require `d` for training regardless of remote attendance.  

3. **Main lighting (a)**:  
   - May be always required (e.g., R01, R03, R10), but some cases (e.g., R12) suggest it may not be necessary for non-large meetings.  

4. **Background music (x) and Decorative lights (y)**:  
   - Not required in any confirmed scenarios. Enabled in R14 and R18 but not rewarded, indicating they are unnecessary.  

## Excluded Possibilities
- **Projector (c)**: Not required if `presentation = false` (e.g., R02, R07).  
- **Video conferencing terminal (d)**: Not required if `remote_attendees = false` (e.g., R07, R08).  
- **Shared whiteboard link (f)**: Not required if `breakout_groups = false` (e.g., R01, R02).  

## Notes
- Devices are evaluated based on up to two attributes (e.g., `large_meeting` and `training` for `a`).  
- Policy may differ from expectations; do not assume device names directly indicate requirements.  
- A failed submission indicates an error in the current episode only.  
- Always confirm the final on-list matches the required devices exactly to avoid failure.
```