# Complete skill directory

## File SKILL.md

---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Device-Attribute Mapping
- **a (Main lighting)**: Always required
- **b (Door occupancy sign)**: Required if `breakout_groups=true` or `large_meeting=true` (never required otherwise)
- **c (Projector)**: Required if `presentation=true` or `training=true`
- **d (Video conferencing terminal)**: Required if `remote_attendees=true`
- **e (Lectern amplification)**: Required if `presentation=true` or `training=true`
- **f (Shared whiteboard link)**: Required if `breakout_groups=true` or `training=true`
- **x (Background music)** and **y (Decorative lights)**: Never required unless explicitly justified.

**Validation**: Only enable devices that earn a reward of 1. Ignore devices that earn 0 even if their names seem relevant.

For detailed evidence supporting these mappings, see [applicability-evidence](references/applicability-evidence.md).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Setup Workflow
1. **Verify attributes**: Check `training`, `presentation`, `remote_attendees`, `breakout_groups`, and `large_meeting` from the request.
2. **Enable devices**: Activate only devices explicitly required by the Device-Attribute Mapping above.
3. **Validation steps**:
   - Confirm `remote_attendees` before enabling video conferencing (d).
   - Ensure `breakout_groups` or `training` is true before enabling shared whiteboard (f).
   - Exclude background music (x) and decorative lights (y) unless explicitly justified.
   - Verify `large_meeting=true` or `breakout_groups=true` before enabling door occupancy sign (b).
4. **Final check**: Confirm the on-list matches required devices exactly before calling `ready()`.

### Execution steps
1. Check if `training=true`: Enable a (main lighting) and e (lectern amplification). If `breakout_groups=true`, also enable b (door occupancy sign).
2. If `remote_attendees=true`: Enable d (video conferencing terminal). If `presentation=true`, also enable c (projector).
3. If `presentation=true`: Enable a (main lighting) and c (projector). If `large_meeting=false`, also enable b (door occupancy sign).
4. If `breakout_groups=true`: Enable f (shared whiteboard link) and b (door occupancy sign).
5. Apply exclusion rule: Disable c (projector) and f (shared whiteboard) if both `presentation=false` and `training=false`.
6. Use `ready()` only when all required devices are enabled and no extraneous devices are on.


## File references/applicability-evidence.md

# Device-Attribute Mappings

**Training with breakout_groups:** Devices a (main lighting), e (lectern amplification), and b (door occupancy sign) are required based on success records.
**Remote attendees with presentation:** Devices d (video conferencing terminal) and c (projector) are required.
**Breakout groups:** Devices f (shared whiteboard link) and b (door occupancy sign) are required.
**Large meetings:** Device b (door occupancy sign) is required.
**Presentation-only:** Devices a (main lighting) and c (projector) are required, with b added if `large_meeting=false`.

**Policy**: Devices are required based on attribute combinations, not assumptions. Always verify with reward feedback.

