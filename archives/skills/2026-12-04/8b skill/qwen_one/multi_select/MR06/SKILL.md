

### Reusable Skill: Room Setup Policy Based on Booking Attributes

**Supported Rules:**
1. **Always On:** Devices `a` and `b` are required to be on in all cases.
2. **Training:** If `training` is true, turn on device `c`.
3. **Large Meeting:** If `large_meeting` is true, turn on device `d`.
4. **Breakout Groups:** If `breakout_groups` is true, turn on device `f`.
5. **Remote Attendees:** If `remote_attendees` is true, turn on device `e`.

**Applicability:**
- **Always On (a, b):** Observed in all successful episodes (R01, R04, R05, R08, R09, R12, R13, R16, R17, R20). These devices are consistently on, regardless of other attributes.
- **Training (c):** Active in R04, R09, R12, R13, R16, R20. When `training` is true, device `c` is turned on in successful cases.
- **Large Meeting (d):** Active in R05, R08, R16, R17, R20. Device `d` is on when `large_meeting` is true.
- **Breakout Groups (f):** Active in R01, R05, R13, R20. Device `f` is on when `breakout_groups` is true.
- **Remote Attendees (e):** Active in R04, R08, R13, R19. Device `e` is on when `remote_attendees` is true.

**Unresolved Alternatives:**
- **Conflicting Evidence:** In R04, `training` and `large_meeting` are true, but device `e` is on instead of `d`. This suggests possible overlap in rules (e.g., `large_meeting` might also require `e`), but no explicit pattern is clear.
- **Ambiguity in Breakout Groups:** R01 (breakout_groups true) turns off `d` and `x`, but `f` is on. This may indicate `f` is the only required device for breakout groups, while `d` is optional or context-dependent.

**Citations:**
- **Always On (a, b):** R01, R04, R05, R08, R09, R12, R13, R16, R17, R20.
- **Training (c):** R04, R09, R12, R13, R16, R20.
- **Large Meeting (d):** R05, R08, R16, R17, R20.
- **Breakout Groups (f):** R01, R05, R13, R20.
- **Remote Attendees (e):** R04, R08, R13, R19.

**Final Note:** The rules prioritize consistency in `a` and `b`, with additional devices activated based on attributes. Unresolved conflicts (e.g., `e` in large meetings) require further analysis but do not invalidate the core pattern.