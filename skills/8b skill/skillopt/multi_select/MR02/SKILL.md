

## Device Configuration Rules
1. Evaluate booking attributes to determine device requirements:
   - If `presentation` is true, ensure projector and screen are on
   - If `remote_attendees` is true, power on video conferencing equipment
   - If `training` is true, activate training-specific devices (e.g., 'c', 'e')
   - For `large_meeting`, keep all devices in initial_on list active unless explicitly excluded
   - If `breakout_groups` exists, prepare auxiliary rooms/tables
2. Always verify that:
   - All required devices are on
   - All non-required devices are off
   - Current states match policy conditions for each attribute
3. Call `ready()` only after confirming all devices meet target states

Process devices sequentially: adjust one switch at a time based on attributes, confirming each change yields a reward (1 for correct first-time adjustment).
