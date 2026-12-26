

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Start with the initial device state** from the booking observation.
2. **Iterate through the required devices** based on the current booking attributes.
3. **Set each device** one at a time using `set_device(device, on)`.
4. **Check the updated on-list** after each change.
5. **Call `ready()`** once all required devices are on and others are off.

## Conditional Rules

### Required Devices by Attributes
- **When `breakout_groups` is true**:
  - **Devices a and b must be on** (confirmed by R01, R04, R06, R11).
  - **Devices d and x must be off** (confirmed by R01, R04, R06, R11).
- **When `training` is true**:
  - **Devices a, b, d, f must be on** (confirmed by R01, R04, R06, R12).
  - **Devices c, e must be on** (confirmed by R06, R12, R16).
- **When `presentation` is true**:
  - **Devices a, d must be on** (confirmed by R09, R13, R16).
- **When `remote_attendees` is true**:
  - **Devices a, c, e must be on** (confirmed by R08, R16, R17).
- **When `large_meeting` is true**:
  - **Devices a, b, c, d, e must be on** (confirmed by R03, R09, R12, R17).
  - **Devices f and y must be off** (confirmed by R03, R07, R11).
- **When `breakout_groups` and `large_meeting` are true**:
  - **Device x must be off** (confirmed by R01, R06, R11).
  - **Device y must be off** (confirmed by R03, R07, R11).

### Exclusions
- **Devices f and y** are **never required** when `breakout_groups` is true (confirmed by R01, R06, R11).
- **Devices f and y** are **never required** when `large_meeting` is false (confirmed by R19, R20).
- **Devices c** is **never required** when `breakout_groups` is false (confirmed by R15, R18).

### Precedence
- **Training** and **large_meeting** take precedence over **breakout_groups** when both are true (confirmed by R04, R06, R12).
- **Presentation** and **remote_attendees** override **breakout_groups** when both are true (confirmed by R08, R16, R17).

## Unresolved Cases
- **Device x** may be required in scenarios where `large_meeting` is true, but this is untested (R01, R06, R11).
- **Device y** may be required in scenarios where `large_meeting` is true, but this is untested (R03, R07, R11).
- **Device c** may be required by **training** and **remote_attendees** when both are true, but this is untested (R16, R17).
- **Device d** may be required by **training** and **large_meeting** when both are true, but this is untested (R04, R12).

## Policy Notes
- Each device is required by **at most two attributes** (confirmed by R01, R04, R06, R12, R20).
- **Devices not required by any attributes** must be off (confirmed by R01, R06, R11, R19, R20).
- **Devices required by two attributes** must be on (confirmed by R01, R04, R06, R12, R20).

## Final Check
Call `ready()` only when:
- All required devices are on.
- All non-required devices are off.
- No device has been toggled more than once (confirmed by R01, R04, R06, R12).
```