

# Device Setup Skill for Meeting Booking

## Application Procedure
1. **Initialize**: Start with all devices off.
2. **Evaluate Attributes**: Check the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
3. **Enable Devices**: Follow the conditional rules below to enable devices.
4. **Confirm Readiness**: Call `ready()` once all required devices are enabled.

## Conditional Rules
### Required Devices
- **Main Lighting (a)**: Always required. Enable regardless of other attributes.
- **Door Occupancy Sign (b)**: Required if `large_meeting` is true. **Unresolved**: May also be always required (conflict with R02/R05).
- **Projector (c)**: Required if `presentation` is true.
- **Video Conferencing Terminal (d)**: Required if `remote_attendees` is true **and** `training` is true. **Unresolved**: Conflicts with R03 (enabled when `remote_attendees` is false) and R02 (failure when `remote_attendees` is false).
- **Lectern Amplification (e)**: Required if `training` is true **or** `presentation` is true.
- **Shared Whiteboard Link (f)**: Required if `breakout_groups` is true **or** `training` is true. **Unresolved**: May be redundant for `training` (conflict with R05/R14).

### Excluded Devices
- **Background Music (x)**: Not required in any confirmed case.
- **Decorative Lights (y)**: Not required in any confirmed case.

## Unresolved Cases
1. **Door Occupancy Sign (b)**: 
   - Conflicting evidence: Some sources suggest it is always required (R05), while others tie it to `large_meeting` (R02). A single example cannot resolve this ambiguity.

2. **Video Conferencing Terminal (d)**: 
   - Conflicting evidence: Enabled in R03 when `remote_attendees` is false (success) and R02 when `remote_attendees` is false (failure). No clear policy to resolve this.

3. **Main Lighting (a)**: 
   - Conflicting evidence: Some sources suggest it is always required (R03), while others tie it to `large_meeting` (R01). No definitive rule.

4. **Shared Whiteboard Link (f)**: 
   - Conflicting evidence: Enabled in R05 for `training` (success) and R14 for `training` (success), but some sources suggest it is only for `breakout_groups` (R05). Ambiguity remains.

## Notes
- **Training Sessions**: Always enable `a`, `e`, and `f` (if `training` is true). `d` is enabled only if `remote_attendees` is true.
- **Large Meetings**: Enable `a` and `b` (if `large_meeting` is true). `b` may be redundant for small meetings.
- **Presentations**: Enable `c` and `e` (if `presentation` is true). `c` may be redundant if `d` is enabled.
- **Breakout Groups**: Enable `f` (if `breakout_groups` is true). `f` may be redundant for `training` sessions.

This skill synthesizes all evidence while acknowledging unresolved conflicts based on the provided sources.