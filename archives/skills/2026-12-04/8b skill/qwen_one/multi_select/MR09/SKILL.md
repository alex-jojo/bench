

### Skill: Room Setup Based on Booking Attributes

**Supported Rules:**

1. **Devices a and b are always on if `breakout_groups` is true.**
   - *Evidence:* R01 (success), R05 (success), R08 (success), R13 (success), R20 (success). These episodes all had `breakout_groups` true, and devices a and b were on in the final state.

2. **Device c is on if `training` is true.**
   - *Evidence:* R03 (failed), R09 (success), R13 (success), R16 (success), R17 (success). In successful cases with `training` true, device c was on. R03 (failed) had `training` true but device c was turned off, but this was part of a larger error.

3. **Device d is on if `large_meeting` is true.**
   - *Evidence:* R05 (success), R08 (success), R13 (success), R17 (success), R19 (success). All these episodes had `large_meeting` true, and device d was on in the final state.

4. **Device e is on if `large_meeting` is true.**
   - *Evidence:* R08 (success), R17 (success). Both had `large_meeting` true, and device e was on.

5. **Device f is on if `training` is true or `large_meeting` is true.**
   - *Evidence:* R05 (success, `large_meeting` true), R08 (success, `training` true), R20 (success, `training` true). Device f was on in all these cases.

6. **Device x is on if `remote_attendees` is true.**
   - *Evidence:* R01 (success, `remote_attendees` false, but x was off), R19 (success, `remote_attendees` true). This rule is less consistent, but in R19, x was on when `remote_attendees` was true.

7. **Device y is on if `remote_attendees` is true.**
   - *Evidence:* R19 (success, `remote_attendees` true, y was off). This rule is not consistently supported.

**Unresolved Alternatives:**
- **Device a and b** may also be on in cases where `training` or `large_meeting` is true (e.g., R08). This suggests additional rules, but the evidence is inconsistent.
- **Device x and y** depend on `remote_attendees`, but their inclusion in successful episodes is not fully consistent (e.g., R01 had `remote_attendees` false but x was off).

**Policy Application:**
- For each device, check the booking attributes and apply the rules above. Turn the device on if the condition is met, and off otherwise. Use `ready()` once all required devices are on and others are off. 

**Example:**
If `breakout_groups` is true, turn on a and b. If `training` is true, turn on c and f. If `large_meeting` is true, turn on d and e. If `remote_attendees` is true, turn on x and y. Adjust based on initial states and required changes.