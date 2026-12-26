

## Policy Application Rule
Always evaluate booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine device requirements. For each device:
1. Check if it's required by any attribute combination
2. Confirm current state matches target state
3. Only toggle devices that need state changes
4. Verify all required devices are on and others are off before calling ready

## Device Policy Rules
1. For large_meeting=true, ensure devices a, c, e, f are on
2. For breakout_groups=true, ensure devices d, x are off
3. For training=true, ensure devices b, y are on
4. For remote_attendees=true, ensure devices g, h are on
5. Always verify all devices are in target state before calling ready

## Verification Procedure
1. After each device change, cross-check with attribute requirements
2. Maintain a checklist of all devices and their required states
3. Only call ready when all required devices are on and all others are off

## Sequential Device Adjustment
Process devices one at a time, using reward feedback to confirm each correction before proceeding to the next device.
