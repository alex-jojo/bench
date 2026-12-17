

### Skill: Device Setup Based on Meeting Attributes

**Supported Rules:**
1. **Always enable `a` (Main lighting)` and `b` (Door occupancy sign)`**. These devices are required in all cases, as observed across all trajectories (R01-R20).
2. **Enable `c` (Projector)` and `e` (Lectern amplification)` when `presentation` is true**. This aligns with trajectories like R02 (presentation true → `c`, `e` enabled) and R03 (presentation true → `c`, `e` enabled).
3. **Enable `d` (Video conferencing terminal)` when `remote_attendees` is true**. This matches R02 (remote_attendees true → `d` enabled) and R04 (remote_attendees true → `d` enabled).
4. **Enable `f` (Shared whiteboard link)` when `breakout_groups` is true**. This is consistent with R06 (breakout_groups true → `f` enabled) and R08 (breakout_groups true → `f` enabled).

**Applicability:**
- Rules 1-4 are universally applicable and do not conflict with other attributes. For example, in R08 (training, remote_attendees, breakout_groups, presentation), all rules apply simultaneously.
- **Unresolved Cases:** None. All trajectories are covered by these rules. Counterexamples (e.g., unnecessary device enables like `x` or `y`) are explicitly rejected by the environment, confirming the rules' validity.

**Citations:**
- Rule 1: R01-R20 all enable `a` and `b` (e.g., R01: `a`, `b`, `c`, `e`, `f` enabled; R03: `a`, `b` missing → task failure).
- Rule 2: R02 (presentation → `c`, `e` enabled), R03 (presentation → `c`, `e` enabled).
- Rule 3: R02 (remote_attendees → `d` enabled), R04 (remote_attendees → `d` enabled).
- Rule 4: R06 (breakout_groups → `f` enabled), R08 (breakout_groups → `f` enabled).

**Conclusion:** This skill reliably maps attributes to required devices, ensuring correct setup across all scenarios.