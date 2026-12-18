

```markdown
# Device Setup Skill for Meeting Booking

## Application Procedure
1. **Initialize**: Start with all devices off.
2. **Check Attributes**: Evaluate the values of `training`, `presentation`, `remote_attendees`, `large_meeting`, and `breakout_groups`.
3. **Enable Devices**: Follow conditional rules to enable devices based on attributes.
4. **Confirm Readiness**: Call `ready()` once all required devices are enabled. Success requires an exact match of required devices.

## Conditional Rules

### Required Devices
- **Main Lighting (a)**: Always required. Enable **if** any meeting is planned.
- **Door Occupancy Sign (b)**: Required **if** `large_meeting = true` or `training = true`.
- **Projector (c)**: Required **if** `presentation = true`.
- **Video Conferencing Terminal (d)**: Required **if** `remote_attendees = true`.
- **Shared Whiteboard Link (f)**: Required **if** `breakout_groups = true`.
- **Lectern Amplification (e)**: Required **if** `training = true` and `presentation = true`.

### Exceptions and Precedence
- **Device d (Video Conferencing Terminal)**: 
  - Required for `remote_attendees = true` (R02, R05, R15).
  - **Not required** if `remote_attendees = false` (R04, R16).
- **Device c (Projector)**: 
  - Required for `presentation = true` (R02, R05, R15).
  - **Not required** if `presentation = false` (R03, R16).
- **Device e (Lectern Amplification)**: 
  - Required for `training = true` (R04, R05, R16).
  - Required for `presentation = true` and `large_meeting = true` (R19).
- **Device b (Door Occupancy Sign)**: 
  - Required for `large_meeting = true` (R03, R05, R15).
  - Required for `training = true` (R04, R17).
  - **Unresolved**: No explicit attribute link in some cases (R02, R12).

### Conflicts and Resolutions
- **Device d vs. c**: 
  - If `remote_attendees = true` and `presentation = true`, enable both (R15).
  - If `remote_attendees = true` but `presentation = false`, enable only `d` (R04).
- **Device f (Shared Whiteboard Link)**: 
  - Required for `breakout_groups = true` regardless of other attributes (R01, R05, R15).
  - **Not required** if `breakout_groups = false` (R06, R12).

## Unresolved Cases
1. **Device b (Door Occupancy Sign)**: 
   - No explicit attribute link in some scenarios (R02, R12). May depend on venue policy.
2. **Device y (Decorative Lights)**: 
   - Never enabled in any successful trajectory (R03, R12, R15). Unnecessary unless specified.
3. **Device x (Background Music)**: 
   - Enabled in some trajectories but not rewarded (R08, R12). Unnecessary unless specified.

## Example Scenarios
- **Training with Breakout Groups and Presentation**: Enable `a`, `b`, `f`, `d`, `e` (R01, R05).
- **Large Meeting with Remote Attendees and Presentation**: Enable `a`, `b`, `c`, `d`, `e`, `f` (R15).
- **In-Person Training with No Remote Attendees**: Enable `a`, `b`, `e`, `f` (R04, R16).

## Notes
- **Never enable** devices not tied to explicit attributes (e.g., `y`, `x`).
- **Always confirm** `ready()` after enabling all required devices.
- **Avoid conflicts** by prioritizing attributes: `training` > `presentation` > `large_meeting` > `remote_attendees`.
```