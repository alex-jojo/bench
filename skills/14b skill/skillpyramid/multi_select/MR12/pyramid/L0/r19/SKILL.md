---
name: multi-select-mr12-r19
description: |
  Provisional Skill for Instance R19
---

### Provisional Skill for Instance R19

**Supported Rules:**  
- **Device `d` (Video conferencing terminal)** is required when `remote_attendees` is true.  
- **Device `c` (Projector)** is required when `presentation` is true.  
- **Device `b` (Door occupancy sign)** is required when `large_meeting` is true.  
- **Device `a` (Main lighting)** is required when `breakout_groups` is true.  

**Applicability:**  
These rules apply to the specific conditions in this episode: `large_meeting = true`, `remote_attendees = true`, `presentation = true`, `breakout_groups = true`, and `training = false`. The successful outcome confirms that enabling devices `a`, `b`, `c`, and `d` satisfies the policy for this combination of attributes.

**Unresolved Alternatives:**  
- **Untested possibilities:** No evidence rules out other devices (e.g., `x` or `y`) being required under different combinations of attributes.  
- **Excluded possibilities:** The failure of other device configurations in this episode (not shown) is not documented, so no definitive exclusions exist beyond this case.  

**Caveats:**  
A single episode cannot establish universal rules. For example, `main lighting` (`a`) might not be required in all `breakout_groups` scenarios, and `door occupancy sign` (`b`) might not be tied exclusively to `large_meeting`. Further data is needed to generalize.  

**Observations from R19:**  
- Enabled `d` (remote_attendees), `c` (presentation), `b` (large_meeting), and `a` (breakout_groups).  
- Outcome: `task_success = true` with these devices.
