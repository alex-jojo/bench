

### Skill: Device Enablement Rules Based on Attributes

**Supported Rules:**
1. **Main Lighting (a)** is always required.
2. **Door Occupancy Sign (b)** is always required.
3. **Projector (c)** is required if `presentation` is true.
4. **Video Conferencing Terminal (d)** is required if `remote_attendees` is true.
5. **Lectern Amplification (e)** is required if `presentation` is true.
6. **Shared Whiteboard Link (f)** is required if `breakout_groups` is true.

**Applicability:**
- **Always Required:** `a` and `b` are enabled in all successful trajectories, regardless of other attributes.
- **Conditional Requirements:** 
  - `c`, `e`, and `f` depend on specific attributes (`presentation`, `remote_attendees`, `breakout_groups`).
  - `d` is required for remote attendees.
- **Unresolved Cases:**
  - **R11** (large group, no presentation, no breakout groups) included `e` (lectern amplification), which is not required by the rules. This may indicate an edge case where `e` is optional or required for large meetings, but this conflicts with other trajectories. The skill preserves this ambiguity, as the policy may vary.

**Citations:**
- **R01, R03, R04, R05, R06, R07, R11, R13, R15, R16, R20** confirm `a` and `b` are always enabled.
- **R01, R03, R04, R05, R06, R07, R16, R20** show `c` and `e` are required for `presentation`.
- **R02, R03, R04, R05, R06, R07, R11, R13, R15, R16, R20** confirm `d` for `remote_attendees`.
- **R02, R03, R04, R05, R06, R07, R12, R13, R15, R16, R20** show `f` for `breakout_groups`.

**Unresolved Alternatives:**
- **R11** included `e` despite no `presentation`, suggesting possible exceptions. The skill retains this as unresolved.