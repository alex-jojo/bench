

```markdown
# Room Setup for Booking Attributes

## Application Procedure
1. **Check the current booking attributes**: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`.
2. **Apply the following rules to determine device states**:
   - Set devices to `on` if required by any of the attributes.
   - Set devices to `off` if not required by any attributes.
3. **Call `ready()`** when all required devices are `on` and all other devices are `off`.

## Conditional Rules

### Device a
- **On**: If `presentation` is true, or `breakout_groups` is true, or `training` is true, or `large_meeting` is true, or `remote_attendees` is true.
- **Off**: If none of the above attributes are true.

### Device b
- **On**: If `breakout_groups` is true, or `training` is true, or `remote_attendees` is true, or `large_meeting` is true.
- **Off**: If none of the above attributes are true.

### Device c
- **On**: If `training` is true, or `presentation` is true, or `large_meeting` is true, or `remote_attendees` is true.
- **Off**: If none of the above attributes are true.

### Device d
- **On**: If `large_meeting` is true, or `breakout_groups` is true, or `training` is true, or `remote_attendees` is true.
- **Off**: If none of the above attributes are true.

### Device e
- **On**: If `large_meeting` is true, or `presentation` is true, or `remote_attendees` is true.
- **Off**: If none of the above attributes are true.

### Device f
- **On**: If `training` is true, or `breakout_groups` is true, or `presentation` is true, or `large_meeting` is true, or `remote_attendees` is true.
- **Off**: If none of the above attributes are true.

### Device x
- **Off**: If `breakout_groups` is true, or `large_meeting` is true, or `remote_attendees` is true.
- **On**: If none of the above attributes are true.

### Device y
- **On**: If `remote_attendees` is true, or `large_meeting` is true, or any other attribute that necessitates it (e.g., based on evidence from R14).
- **Off**: If none of the above attributes are true.

## Unresolved Cases
- **Device y**: The required state is uncertain as some sources indicate it should be on, while others say it's off. Based on evidence from R14, it is required to be on when any attribute that necessitates it is true.
- **Device x**: The required state is off if `breakout_groups`, `large_meeting`, or `remote_attendees` is true, but this may conflict with other attributes. However, based on the sources, this rule holds.

## Policy Note
- Devices are determined by up to two attributes. If multiple attributes apply, the device is on if required by any of them.
- The final state must match the target configuration as determined by the attributes, ensuring all required devices are `on` and others are `off`.
```