

## Policy Application Guidelines

1. **Attribute Mapping**: For each device, determine if it should be on/off based on the booking's attributes. The policy may require a device to be on/off always, never, or conditionally based on up to two attributes.

2. **Device Evaluation**: Evaluate each device independently. For example, if breakout_groups is true, certain devices may need to be on/off. Check the policy rules for each device.

3. **Iterative Adjustment**: Turn devices on/off one at a time, observing the updated state. Only proceed to the next device after confirming the current change was successful (ok: true).

4. **Final Verification**: Before calling `ready()`, ensure all required devices are on and all others are off according to the policy. Double-check against the booking attributes to confirm compliance.

## Policy Implementation Rules

1. **Attribute-Device Mapping**: Evaluate each device against the booking's attributes using the fixed policy. For example:
   - If `remote_attendees` is true, ensure video conferencing devices are on.
   - If `training` is true, activate presentation tools.

2. **Device Catalog Validation**: Only interact with devices listed in the initial observation. Do not modify devices not present in the starting `on-list`.

3. **State Verification**: Before calling `ready()`, cross-check the final `on-list` against the policy-derived target state. Ensure all required devices are on and non-required devices are off.

### Device Configuration Rules

1. **Training Sessions**: If `training` is true, ensure devices `c` and `e` are on. These are required for training equipment.
2. **Large Meetings**: If `large_meeting` is true, ensure device `x` is off (to disable small-group settings) and device `b` is on (for additional lighting).
3. **Breakout Groups**: If `breakout_groups` is true, ensure device `d` is on (to enable group partitioning) and device `y` is off (to disable main room settings).
4. **Remote Attendees**: If `remote_attendees` is true, ensure device `a` is on (for video conferencing) and device `f` is off (to disable in-person only settings).

## Attribute Prioritization
Prioritize devices conditionally required by booking attributes, ensuring they are in the correct state before confirming room readiness.
