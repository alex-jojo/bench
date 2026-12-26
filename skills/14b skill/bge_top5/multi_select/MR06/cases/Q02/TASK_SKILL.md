<trajectory_skill id="R01">


### Provisional Skill for Device Setup

**Supported Rules (Based on Observations in R01):**
- **Enable `d` (Video conferencing terminal)** when `remote_attendees` is true.  
  *Evidence:* Enabled in R01 where remote attendees were present.  
- **Enable `c` (Projector)** when `presentation` is true.  
  *Evidence:* Enabled in R01 for the planned presentation.  
- **Enable `b` (Door occupancy sign)** when `large_meeting` is true.  
  *Evidence:* Enabled in R01 for a large group.  
- **Enable `a` (Main lighting)** when `large_meeting` is true.  
  *Evidence:* Enabled in R01 for a large group, though this may also be a default requirement for large spaces.

**Unresolved Alternatives:**
- **`a` (Main lighting)** could be required for all meetings (not just large ones) or only when combined with other conditions (e.g., `presentation` or `remote_attendees`).  
- **`b` (Door occupancy sign)** might be required for any meeting, not just large ones, but the evidence here only confirms its use in large meetings.  

**Excluded Possibilities (Ruled Out by Evidence):**
- **`e` (Lectern amplification)** is not required when `training` is false (as in R01).  
- **`f` (Shared whiteboard link)** is not required when `breakout_groups` is false (as in R01).  
- **`x` (Background music)** and **`y` (Decorative lights)** are not required in this case, but their exclusion is not definitive due to limited data.  

**Applicability:**  
This skill applies to scenarios with `large_meeting`, `remote_attendees`, and `presentation` attributes. It does not address cases with `training` or `breakout_groups` unless further evidence is available.  

**Caveat:**  
A single example cannot confirm universal rules. For instance, `a` (Main lighting) might be required in all cases, but this is not yet verified. Alternative explanations (e.g., lighting being a default) remain possible.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill for Device Configuration

**Supported Rules (Confirmed by Observations):**  
- **`a` (Main lighting)** is required for all bookings.  
- **`b` (Door occupancy sign)** is required to indicate room availability.  
- **`d` (Video conferencing terminal)** is required when `remote_attendees` is true.  
- **`e` (Lectern amplification)** is required for `training` sessions.  

**Excluded Devices (Evidence Rules Out):**  
- **`c` (Projector)** is **not** required here. Enabling it earned 0 reward, and the task failed with extra devices.  
- **`x` (Background music)** and **`y` (Decorative lights)** are **not** required for this configuration.  

**Unresolved Alternatives (Untested Possibilities):**  
- Whether **`c`** is required for `training` sessions (this episode does not confirm or rule it out).  
- Whether **`f` (Shared whiteboard link)** is required for `training` or `remote_attendees` (not tested here).  

**Applicability:**  
This rule applies to scenarios with:  
- `training` = true,  
- `remote_attendees` = true,  
- `large_meeting` = false,  
- `presentation` = false,  
- `breakout_groups` = false.  

**Citations:**  
- Trajectory **R04** shows rewards for `a`, `b`, `d`, `e` (confirmed required).  
- Task failure in **R04** confirms that enabling `c`, `x`, `y` was incorrect.  

**Note:** A single episode cannot establish universal rules (e.g., "always require `c` for training"). Alternative configurations may exist depending on untested attributes.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Device Setup

**Supported Rules:**
- **Enable "Main lighting" (a)** when `large_meeting` is true (observed in R05, confirmed by successful task completion).
- **Enable "Video conferencing terminal" (d)** when `remote_attendees` is true (R05: remote attendees → device d enabled, task success).
- **Enable "Door occupancy sign" (b)** when `large_meeting` is true (R05: large group → device b enabled, task success).
- **Enable "Shared whiteboard link" (f)** when `breakout_groups` is true (R05: breakout groups → device f enabled, task success).

**Applicability:**
- These rules apply to the observed conditions in R05: `large_meeting = true`, `remote_attendees = true`, `breakout_groups = true`, `training = false`, `presentation = false`.
- The successful task completion in R05 confirms that these four devices (a, b, d, f) are required under these conditions.

**Unresolved Alternatives:**
- **Untested possibilities:** 
  - Whether `shared_whiteboard_link` (f) is required for `breakout_groups` in other scenarios (e.g., without `large_meeting`).
  - Whether `door_occupancy_sign` (b) is required only for `large_meeting` or also for other attributes (e.g., `training`).
- **Excluded possibilities:**
  - Devices like `projector` (c) or `lectern amplification` (e) are not required here, as `presentation = false` and `training = false` (no evidence of necessity in this case).

**Caveats:**
- A single episode (R05) cannot confirm universal rules (e.g., "always enable a for large_meeting"). Alternative explanations (e.g., device b being a default for all meetings) remain possible.
- The policy may require additional attributes (e.g., `presentation` or `training`) to influence device selection in other cases, but they were not active here.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Instance R06

**Supported Rules**  
1. **Training sessions with breakout groups require Shared whiteboard link (f)**: Enabled in this case (`training=true`, `breakout_groups=true`).  
2. **Large meetings may require Door occupancy sign (b)**: Enabled here (`large_meeting=true`), but untested for small groups.  
3. **Lectern amplification (e) is required for training sessions**: Enabled when `training=true`, though not explicitly tied to other attributes.  
4. **Main lighting (a) is enabled for all meetings**: Always on in this case, but unclear if it’s universally required (no counterexamples yet).  

**Excluded Possibilities**  
- **Video conferencing terminal (d)** is not required when `remote_attendees=false` (all in-person).  
- **Projector (c)** is not needed when `presentation=false`.  

**Unresolved Cases**  
- **Decorative lights (y)** and **background music (x)** are untested and may depend on unstated preferences.  
- **Breakout_groups=true** might interact with other devices (e.g., `f` for whiteboards, but not confirmed for other attributes).  

**Citations**  
- Trajectory R06: Enabled devices `a`, `b`, `e`, `f` under conditions `training=true`, `large_meeting=true`, `breakout_groups=true`, `remote_attendees=false`, `presentation=false`.  
- Outcome: Task success confirms these devices were correct for the observed conditions.  

**Applicability**  
This skill applies to training sessions with large groups and breakout groups, but further data is needed to generalize beyond this case.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill for Device Setup in Training Sessions

**Supported Rules:**
1. **Training Sessions Require Core Devices:**  
   - **Devices `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), `e` (Lectern amplification), and `f` (Shared whiteboard link)** are enabled and rewarded in this episode. These are likely required for **training sessions** (training=true), especially when a **presentation** (presentation=true) and **breakout groups** (breakout_groups=true) are involved.  
   - **Evidence:** Rewards were given for enabling these devices (steps 1, 2, 4, 5, 6), and their inclusion aligns with the task's attributes (training, presentation, breakout_groups).

2. **Remote Attendees Imply Video Conferencing:**  
   - **Device `d` (Video conferencing terminal)** was enabled but **not rewarded** (step 7). This suggests it is **not required** when **remote_attendees=false** (as in this case).  
   - **Evidence:** The initial request explicitly states "everyone will attend in person," and enabling `d` did not contribute to the final score.

3. **Decorative Lights Are Unnecessary in Small Groups:**  
   - **Device `y` (Decorative lights)** was enabled but **not rewarded** (step 3). This may indicate it is **not required** for **small meetings** (large_meeting=false).  
   - **Evidence:** No reward was given, and the task failed despite its inclusion, suggesting it was an unnecessary addition.

**Unresolved Alternatives:**  
- **Breakout Groups and Shared Whiteboard:** While `f` (shared whiteboard) was rewarded, it is unclear if this is strictly required for **breakout_groups=true** or if other devices (e.g., `c` for presentations) are more critical.  
- **Main Lighting and Door Sign:** These may be **always required** for any booking, but the policy does not explicitly confirm this.  

**Excluded Possibilities:**  
- **Video Conferencing (`d`)** is **not required** when **remote_attendees=false** (confirmed by 0 reward and task failure).  
- **Decorative Lights (`y`)** are **not required** for **small groups** (large_meeting=false) (confirmed by 0 reward and task failure).  

**Caveats:**  
- This skill is based on a **single episode** and cannot establish universal rules (e.g., "always" or "never").  
- **Alternative explanations** exist (e.g., `y` might be required for specific training types not mentioned here).  

**Trajectory Cited:**  
- Episode `R18` (initial request: training=true, remote_attendees=false, presentation=true, breakout_groups=true, large_meeting=false).  
- Observations: Rewards for `a`, `b`, `c`, `e`, `f`; 0 for `d`, `y`. Final task failure despite enabling 7 devices.
</trajectory_skill>