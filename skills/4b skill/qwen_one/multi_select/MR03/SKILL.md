

### Skill: Device Enablement Based on Meeting Attributes

**Rules:**
1. **Always Enable:**
   - `a` (Main lighting) and `b` (Door occupancy sign) are required in all cases.

2. **Training Session:**
   - Enable `c` (Projector) and `f` (Shared whiteboard link) if the meeting is a training session.

3. **Presentation:**
   - Enable `c` (Projector) and `e` (Lectern amplification) if a presentation is planned.

4. **Remote Attendees:**
   - Enable `d` (Video conferencing terminal) if remote attendees are present.

5. **Breakout Groups:**
   - Enable `d` (Video conferencing terminal) and `f` (Shared whiteboard link) if breakout groups are required.

6. **Large Group:**
   - Enable `e` (Lectern amplification) if the group is described as large.

**Applicability:**
- **`a` and `b`** are always enabled.
- **`c`** is enabled for training or presentation.
- **`d`** is enabled for remote attendees or breakout groups.
- **`e`** is enabled for large groups or presentations.
- **`f`** is enabled for training or breakout groups.

**Unresolved Cases:**
- In **R07**, the enabled devices included `c`, `b`, and `d`, but the outcome was failure. This may indicate an exception where `f` (whiteboard) is not required in certain contexts, though the rule suggests it should be for training. This case highlights a potential ambiguity in the policy for small groups with training and breakout groups.

**Example:**
For a **large group** with **remote attendees**, **training**, and **breakout groups**, the required devices are `a`, `b`, `c`, `d`, `e`, and `f`. This aligns with successful cases like **R05** and **R04**.