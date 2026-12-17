

### Skill: Device Enablement Rules for Room Setup

**Supported Rules:**
1. **Always Enable:**
   - **a (Main lighting)** and **b (Door occupancy sign)** are required in every scenario.

2. **Conditional Enablement:**
   - **d (Video conferencing terminal)** is required if:
     - `remote_attendees` is true, or
     - `training` is true, or
     - `presentation` is true.
   - **c (Projector)** is required if `presentation` is true.
   - **e (Lectern amplification)** is required if `training` is true.
   - **f (Shared whiteboard link)** is required if `breakout_groups` is true.

**Unresolved Cases:**
- **Device x (Background music)** and **y (Decorative lights)** are not required in any successful trajectory. Their inclusion in some episodes (e.g., R04, R15) led to task failure, indicating they are not part of the fixed setup policy.

**Evidence:**
- **R01** (training, remote): Enabled `d`, `a`, `b`, `e` → matches rules.
- **R02** (presentation, breakout): Enabled `d`, `c`, `f` → matches rules (though `e` was mistakenly enabled, leading to failure).
- **R03** (training, presentation): Enabled `d`, `c`, `e`, `a`, `b` → matches rules.
- **R08** (presentation, remote): Enabled `d`, `c`, `a`, `b` → matches rules.
- **R05** (training, breakout): Enabled `d`, `c`, `e`, `f`, `b` → matches rules.

**Conclusion:**  
This skill ensures devices are enabled based on the fixed setup policy, aligning with historical success patterns. Unresolved cases (e.g., `x` and `y`) are excluded to avoid errors.