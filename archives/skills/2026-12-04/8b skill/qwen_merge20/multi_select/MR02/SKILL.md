

```markdown
# Room Setup Skill for MR02

## Application Procedure
1. **Initialize** by checking the current on-list of devices.
2. **Iterate through the following rules** in priority order:
   - **Rule 1**: If `breakout_groups` is **true**, turn **device 'a' on**, **turn 'd' and 'x' off** (R01, R10). If 'b' was initially on, leave it on (R01).
   - **Rule 2**: If `training` is **true**, turn **'a' and 'b' on** (R04, R07), **turn 'c' off** (R06, R15), **turn 'd' off** (R02, R15).
   - **Rule 3**: If `large_meeting` is **true**, turn **'a', 'b', 'c', 'e' on** (R09, R14), **turn 'd' and 'x' off** (R09, R15).
   - **Rule 4**: If `remote_attendees` is **true**, turn **'a' and 'b' on** (R07, R16), **turn 'f' and 'x' off** (R15, R16).
   - **Rule 5**: If `presentation` is **true**, turn **'a' and 'x' on** (R02, R15, R20), **turn 'd' and 'y' off** (R15).
   - **Rule 6**: If `breakout_groups` is **false**, **turn 'f' off** (R03, R10), **turn 'd' and 'x' off** (R09, R15) unless another rule overrides.
3. **After applying all rules**, call `ready()` if all required devices are on and others are off. If the initial state matches the target, call `ready()` immediately.

## Conditional Rules
- **Breakout Groups (true)**:
  - **Device 'a' must be on** (R01, R10).
  - **Devices 'd' and 'x' must be off** (R01, R10).
  - **Device 'b' remains on if initially on** (R01).
  - **Devices 'e' and 'f' must be off** (R03, R10).
- **Training (true)**:
  - **Devices 'a' and 'b' must be on** (R04, R07).
  - **Device 'c' must be off** (R06, R15).
  - **Device 'd' must be off** (R02, R15).
- **Large Meeting (true)**:
  - **Devices 'a', 'b', 'c', 'e' must be on** (R09, R14).
  - **Devices 'd' and 'x' must be off** (R09, R15).
- **Remote Attendees (true)**:
  - **Devices 'a' and 'b' must be on** (R07, R16).
  - **Devices 'f' and 'x' must be off** (R15, R16).
- **Presentation (true)**:
  - **Devices 'a' and 'x' must be on** (R02, R15, R20).
  - **Devices 'd' and 'y' must be off** (R15).
- **Breakout Groups (false)**:
  - **Device 'f' must be off** (R03, R10).
  - **Devices 'd' and 'x' must be off** (R09, R15) unless another rule overrides.

## Unresolved Cases
1. **Device 'b' status**: 
   - The initial state of 'b' being on is not definitively tied to any attribute (R01, R07). It may be a default state or linked to other attributes not tested.
2. **Device 'y' status**:
   - Turning 'y' on in R07 did not earn a reward, suggesting it is not required for the observed attributes. However, its necessity in other scenarios (e.g., breakout_groups) remains untested.
3. **Conflicting Rules**:
   - **Breakout Groups (true)**: R01 requires 'd' and 'x' off, while R10 suggests they should remain on. This conflict is unresolved and depends on the specific booking attributes.
   - **Large Meeting (true)**: R09 requires 'a', 'b', 'c', 'e' on, while R14 adds 'e' as a required device. No conflict here, but additional devices may be needed in other cases.
4. **Device 'd' and 'x' in Large Meetings**:
   - R09 and R15 consistently require 'd' and 'x' off for large meetings, but R14's failure suggests an untested requirement for 'd' or 'y'.

## Excluded Possibilities
- **Device 'c' for Remote Attendees**: No evidence links 'c' to remote_attendees (R07, R16).
- **Device 'e' for Breakout Groups**: R03 and R10 suggest 'e' may be required, but the observed failure in R03 indicates it was not addressed.
- **Device 'f' for Training**: R15 shows 'f' was turned off for training, but its necessity in other scenarios is untested.

## Final Notes
- **Priority Order**: Apply rules in the order listed above to resolve conflicts. For example, breakout_groups rules override training/large_meeting rules if attributes overlap.
- **Device Catalog**: Always verify device roles against the catalog (e.g., 'a' = projector, 'x' = screen) for precise mappings.
- **Task Success**: If the initial state matches the target, call `ready()` immediately. Otherwise, proceed with adjustments.
```