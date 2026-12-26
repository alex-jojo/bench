# Complete skill directory

## File SKILL.md

---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

### Attribute-Based Device Rules
- **Presentation (presentation: true):** Enable `a`, `b`, `d`; disable `f`, `y` (see [applicability-evidence.md](references/applicability-evidence.md)).
- **Training (training: true):** Enable `b`, `d`; disable `f`, `y`. If `breakout_groups: true`, disable `e`, `f` to avoid distractions.
- **Remote Attendees (remote_attendees: true):** Enable `z`, `aa`, `c`, `d` (video conferencing, cameras, microphones). If `training: true`, also enable `a`, `e` (hybrid mode).
- **Breakout Groups (breakout_groups: true):** Enable `k`, `m` (group collaboration tools); disable `x`, `y` (non-collaboration devices). If `training: true`, disable `e`, `f`.
- **Large Meeting (large_meeting: true):** Enable `g`, `h` (lighting, audio reinforcement). If `breakout_groups: true`, also enable `b`, `d`.
- **State Preservation:** Devices already in the correct state must remain unchanged. Always consult the device catalog for attribute-specific mappings.

## Procedure

### Setup Procedure
1. **Initial State Check:** Cross-reference the starting `on` array with booking attributes to identify misaligned devices.
2. **Attribute Validation:** Check `presentation`, `remote_attendees`, `training`, `breakout_groups`, and `large_meeting` attributes.
3. **Device Mapping:** Consult [applicability-evidence.md](references/applicability-evidence.md) to determine required device states based on active attributes.
4. **Adjust Devices Sequentially:** Use `set_device()` to enable required devices and disable non-essential ones (one switch per step). Confirm each change with `ready()` after all adjustments.
5. **Final Verification:** Ensure all required devices are on and others are off. Call `ready()` only when the final state matches policy.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Device-state rules derived from successful meeting setups
---
# Applicability Evidence Examples

## Attribute-Device Mappings
**Presentation (true):**
- Enable: `a`, `b`, `d`
- Disable: `f`, `y`

**Training (true):**
- Enable: `b`, `d`
- Disable: `f`, `y`
- If `breakout_groups: true`, disable `e`, `f`

**Remote Attendees (true):**
- Enable: `z`, `aa`, `c`, `d`
- If `training: true`, also enable `a`, `e` (hybrid mode)

**Breakout Groups (true):**
- Enable: `k`, `m`
- Disable: `x`, `y`
- If `training: true`, disable `e`, `f`

**Large Meeting (true):**
- Enable: `g`, `h`
- If `breakout_groups: true`, also enable `b`, `d`

## Hybrid Mode (presentation + remote_attendees)
**Condition:** `presentation: true` AND `remote_attendees: true`
**Action:** Enable `a`, `b`, `c`, `e` (supports hybrid presentation/training)
**Evidence:** Success records R16, R17

## Breakout Group Power Management
**Condition:** `breakout_groups: true`
**Action:** Disable non-collaboration devices (`x`, `y`)
**Evidence:** Success record R17

## Final Verification
**Procedure:** After adjustments, call `ready()` to confirm exact target state matches policy.

