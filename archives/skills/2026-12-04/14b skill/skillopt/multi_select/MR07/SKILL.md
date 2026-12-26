

## Policy Application Rules

1. **Evaluate each device against the booking attributes** using the fixed setup policy.
2. **Determine required state** for each device based on: 
   - Whether it's always required, never required, or conditionally required (based on up to two attributes).
3. **Compare current state** with required state for each device.
4. **Only toggle devices** that are in the wrong initial state according to the policy.

## Setup Policy Rules

**1. Presentation Mode**
- If `presentation` is true, ensure `projector` and `screen` are on.
- If `presentation` is false, turn off `projector` and `screen`.

**2. Remote Attendees**
- If `remote_attendees` is true, enable `video_conferencing` and `microphone_array`.
- If `remote_attendees` is false, disable these devices.

**3. Training Sessions**
- For `training` = true, activate `whiteboard` and `document_camera`.
- For `training` = false, keep these devices off unless needed for regular meetings.

**4. Large Meetings**
- When `large_meeting` is true, ensure `additional_lighting` and `sound_system` are on.
- For small meetings, disable these unless required by other attributes.

**5. Breakout Groups**
- If `breakout_groups` is true, enable `group_audio` and `auxiliary_screen`.
- When false, keep these devices off.

## Device State Decision Process

- For each device in the catalog:
  - Check if it's required by the policy using the booking's attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).
  - If required and currently off → turn on.
  - If not required and currently on → turn off.
  - If already in correct state → skip.

## Incremental Adjustment
Use set_device() to toggle individual devices to their target state. Verify each change using the updated on-list observation to ensure progress toward the final configuration.
