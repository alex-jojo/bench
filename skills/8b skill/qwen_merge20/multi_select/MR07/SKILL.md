

```markdown
# Device Enablement Skill for Meeting Booking

## Application Procedure
1. Enable devices one at a time based on the conditional rules below.
2. Confirm room readiness by calling `ready()` after all required devices are enabled.
3. Verify the final on-list matches the required devices exactly. Extra or missing devices cause failure.

## Conditional Rules
### Always Required
- **Main lighting (a)**: Enabled unconditionally for all bookings (baseline visibility).

### Attribute-Specific Requirements
- **Door occupancy sign (b)**: 
  - Required if `large_meeting = true` **or** `training = true` (conflict resolved by prioritizing `large_meeting` when both are true).
- **Projector (c)**: Required if `presentation = true`.
- **Video conferencing terminal (d)**: Required if `remote_attendees = true`.
- **Lectern amplification (e)**: 
  - Required if `training = true` **or** `presentation = true`.
- **Shared whiteboard link (f)**: Required if `breakout_groups = true`.

### Exclusions
- **Background music (x)** and **Decorative lights (y)**: Never required unless explicitly tied to an attribute (e.g., `presentation` or `training`), which is not observed in this instance.

## Unresolved Cases
1. **Door occupancy sign (b)**: 
   - Conflicting evidence suggests it may be required for `training = true` even when `large_meeting = false` (e.g., R01, R04). This remains unresolved without explicit policy linkage.
2. **Main lighting (a)**: 
   - While always enabled, its necessity in all scenarios is not conclusively tied to attributes (e.g., R03 shows reward for enabling `a` but task failure suggests it may not be critical in some contexts).
3. **Lectern amplification (e)**: 
   - May be redundant with `c` in breakout groups (R06), but trajectory evidence supports its inclusion for `training` or `presentation`.

## Precedence Rules
- If multiple conditions apply to a device (e.g., `training = true` and `large_meeting = true`), prioritize the attribute explicitly mentioned in the request.
- Devices tied to **training** (e.g., `e`, `c`, `b`) take precedence over those for **large_meeting** when both attributes are true.

## Final Validation
- A successful `ready()` call confirms the on-list matches the required devices.
- Failed submissions (e.g., extra devices like `x`, `y`, or missing `d`/`c`/`e`) indicate unresolved dependencies or policy gaps.
```