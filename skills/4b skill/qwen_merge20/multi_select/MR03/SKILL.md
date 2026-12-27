

```markdown
# Device Selection Skill for Booking

## Application Procedure
1. **Enable devices** based on the following conditions:
   - **Projector (c)**: Required if `presentation` is true or `training` is true.
   - **Video conferencing terminal (d)**: Required if `remote_attendees` is true or `breakout_groups` is true.
   - **Lectern amplification (e)**: Required if `presentation` is true.
   - **Shared whiteboard link (f)**: Required if `breakout_groups` is true.
   - **Main lighting (a)**: Required if `large_meeting` is true.
   - **Door occupancy sign (b)**: Required if `large_meeting` is true.
2. **Confirm the room is ready** by calling `ready()` after enabling all required devices.
3. **Verify the final on-list** contains exactly the required devices. Missing or extra devices cause failure.

## Conditional Rules
- **Projector (c)**:  
  - Required if `presentation` is true (for audio-visual support).  
  - Required if `training` is true (for training sessions).  
  - **Note**: Not required if `presentation` is false and `training` is false.

- **Video conferencing terminal (d)**:  
  - Required if `remote_attendees` is true (for remote participation).  
  - Required if `breakout_groups` is true (for group collaboration).  
  - **Note**: Not required if `remote_attendees` is false and `breakout_groups` is false.

- **Lectern amplification (e)**:  
  - Required if `presentation` is true (for audio support).  
  - **Note**: Not required if `presentation` is false.

- **Shared whiteboard link (f)**:  
  - Required if `breakout_groups` is true (for group collaboration).  
  - **Note**: Not required if `breakout_groups` is false.

- **Main lighting (a)**:  
  - Required if `large_meeting` is true (for large groups).  
  - **Note**: Not required if `large_meeting` is false.

- **Door occupancy sign (b)**:  
  - Required if `large_meeting` is true (for occupancy indication).  
  - **Note**: Not required if `large_meeting` is false.

- **Background music (x)** and **Decorative lights (y)**:  
  - **Not required** unless explicitly stated in the request or policy.  
  - **Note**: Enabled in some trajectories but not required based on attributes.

## Unresolved Cases
1. **Door occupancy sign (b)**:  
   - Enabled in some cases even if `large_meeting` is false. The policy does not explicitly require it for small meetings, but it may be part of a fixed setup.

2. **Video conferencing terminal (d)**:  
   - Enabled in some cases when `remote_attendees` is false but `breakout_groups` is true. The policy does not explicitly tie it to `breakout_groups`, but it is included in some trajectories.

3. **Shared whiteboard link (f)**:  
   - Required if `breakout_groups` is true, but not explicitly tied to `training` or `presentation` in all cases.

4. **Lectern amplification (e)**:  
   - Enabled in some cases even if `presentation` is false. This may be due to training-specific needs or untested alternatives.

5. **Main lighting (a)**:  
   - Required for `large_meeting`, but not explicitly tied to `training` or `presentation` in all cases.

6. **Background music (x)** and **Decorative lights (y)**:  
   - Not required by attributes but may be included in some trajectories due to fixed policies or untested possibilities.

## Policy Notes
- **Fixed Setup**: Main lighting (a) is always required for large meetings, even if other attributes are false.
- **Conflicts**: If two rules apply to the same device under different conditions, prioritize the attribute that is explicitly stated in the request.
- **Failure Handling**: If the final on-list includes unnecessary devices (e.g., `x`, `y`, `e`), the task fails. Ensure only required devices are enabled.

## Example
For a booking with `large_meeting = true`, `presentation = true`, `remote_attendees = false`, and `breakout_groups = true`:
- **Enable**: a (Main lighting), b (Door occupancy sign), c (Projector), e (Lectern amplification), d (Video conferencing terminal), f (Shared whiteboard link).
- **Confirm**: Call `ready()` after enabling all devices.
- **Verify**: Final on-list must match the required set; extra devices (e.g., `x`, `y`) cause failure.
```