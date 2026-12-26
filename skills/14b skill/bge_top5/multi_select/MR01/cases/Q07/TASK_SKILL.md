<trajectory_skill id="R01">


### Provisional Skill for Device Configuration

**Supported Rules:**  
When **presentation**, **remote_attendees**, **training**, and **breakout_groups** are all true (and **large_meeting** is false), the required devices include:  
- `a` (Main lighting)  
- `b` (Door occupancy sign)  
- `c` (Projector)  
- `d` (Video conferencing terminal)  
- `e` (Lectern amplification)  
- `f` (Shared whiteboard link)  

**Applicability:**  
This configuration was confirmed in trajectory **R01**, where the initial request matched the above conditions. The successful outcome (`task_success: true`) indicates these devices were necessary for the room to be ready under these attributes.

**Unresolved Alternatives:**  
- The evidence does not rule out scenarios where **some devices** (e.g., `a` or `b`) might be optional in similar cases.  
- The policy allows for variations in device requirements, so this rule applies **only to the observed conditions** in **R01**.  

**Citations:**  
- Trajectory **R01** enabled devices `a`, `b`, `c`, `d`, `e`, and `f` under the stated conditions.  
- The final `ready()` call confirmed the on-list matched the required set.  

**Note:** A single example cannot establish universal rules. This skill reflects the observed necessity of these devices in this specific case.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Device Setup

**Supported Rules (Established by Observations):**  
- **When `presentation = true`, `remote_attendees = true`, `large_meeting = true`, and `breakout_groups = true`, enable devices `c` (Projector), `d` (Video conferencing terminal), `e` (Lectern amplification), `f` (Shared whiteboard link), `a` (Main lighting), and `b` (Door occupancy sign).**  
  *Evidence:* Trajectory **R07** successfully enabled these devices under the described conditions and achieved `task_success = true`.

**Unresolved Alternatives:**  
- **Untested possibilities:** The policy allows for device requirements based on up to two attributes. For example, `a` (Main lighting) might be required only for `large_meeting = true`, while `b` (Door occupancy sign) might be optional in smaller meetings.  
- **Excluded cases:** No evidence supports that `training = true` or `breakout_groups = false` would exclude any of these devices.  

**Constraints:**  
- This rule applies only to the specific combination of attributes in **R07**. Other scenarios (e.g., `training = true` or `remote_attendees = false`) may require different configurations.  
- **No device is labeled as "always required" or "never required"** based on this single example.  

**Citations:**  
- Trajectory **R07** confirms the inclusion of `a`, `b`, `c`, `d`, `e`, `f` under the given conditions.  
- No contradictory evidence exists in this episode.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill for Instance R08

**Supported Rules:**  
- **Enable `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), and `e` (Lectern amplification)** when the request includes:  
  - A **training session** (`training = true`)  
  - A **presentation** (`presentation = true`)  
  - **Breakout groups** (`breakout_groups = true`)  
  - **In-person attendees** (`remote_attendees = false`)  

**Applicability:**  
This configuration succeeded in R08 under the above conditions. The enabled devices align with the needs of a training session requiring presentation tools (`c`, `e`), room occupancy indication (`b`), and general lighting (`a`).  

**Excluded Possibilities:**  
- **`d` (Video conferencing terminal)** is **not required** when `remote_attendees = false` (as in R08).  
- **`x` (Background music)** and **`y` (Decorative lights)** are **not required** for this scenario, as they were not enabled and did not contribute to success.  

**Unresolved Alternatives:**  
- **`f` (Shared whiteboard link)** was not enabled in R08 but may be required in other cases involving collaborative activities (e.g., breakout groups with shared tasks). This example does not confirm or rule out its necessity.  
- **`a` (Main lighting)** may be required for all sessions, but this cannot be confirmed from a single example.  

**Citations:**  
- R08: Enabled `a`, `b`, `c`, `e` with `task_success = true`.  
- Reward increments confirm these devices were deemed required.  

**Note:** This rule applies **only to the observed conditions**. Other attributes (e.g., `large_meeting`) may alter device requirements in untested scenarios.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill for Instance R09

**Supported Rules:**
- **Enable Main lighting (a)**: Required for any session (untested if optional for small groups).
- **Enable Projector (c)**: Required when `presentation` is true (observed reward +1 here).
- **Enable Video conferencing terminal (d)**: Required when `remote_attendees` is true (observed reward +1 here).
- **Enable Lectern amplification (e)**: Required when `training` is true (observed reward +1 here).

**Exclusions:**
- **Do not enable Door occupancy sign (b)**: Unnecessary for this case (no mention of occupancy tracking in the request; included here but caused failure).
- **Do not enable Background music (x)**: Unnecessary for a training session with a presentation (included here but caused failure).

**Unresolved Alternatives:**
- Whether **Main lighting (a)** is required for small groups (evidence only shows it was enabled here, but no explicit rule).
- Whether **Shared whiteboard link (f)** is required for training sessions (not tested in this episode).
- Whether **Decorative lights (y)** are ever required (untested).

**Observations:**
- The episode failed because **extra devices (b, x)** were enabled, violating the policy of exact matches. Correct devices (a, c, d, e) were enabled but **additional devices caused failure**.
- Rewards confirmed that **c, d, e** were required for this configuration (presentation, remote_attendees, training). **a** was enabled but its necessity is not definitively ruled in or out by this episode alone.

**Applicability:**
- Apply these rules when `presentation`, `remote_attendees`, and `training` are true, and `large_meeting`/`breakout_groups` are false.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Device Setup in Training Sessions

**Supported Rules Based on Observations (Episode R14):**
1. **Video Conferencing Terminal (d)** is required when `remote_attendees = true` (confirmed by reward=1 on first enable).
2. **Door Occupancy Sign (b)** is required in training sessions (`training = true`) despite no explicit mention in the request (reward=1 on first enable).
3. **Lectern Amplification (e)** is required for training sessions (`training = true`) (reward=1 on first enable).
4. **Shared Whiteboard Link (f)** is required when `breakout_groups = true` (reward=1 on first enable).

**Excluded Devices (Evidence Rules Out):**
- **Decorative Lights (y)** are not required (reward=0 on enable).
- **Projector (c)** is not required when `presentation = false` (reward=0 on enable).
- **Main Lighting (a)** is not required (reward=1 but likely coincidental; task failed with it enabled).

**Unresolved Alternatives:**
- The policy may require **Door Occupancy Sign (b)** only in training sessions, but this is not explicitly stated in the reference material.
- **Shared Whiteboard Link (f)** could be tied to `breakout_groups = true`, but its necessity for training sessions alone is unconfirmed.
- The inclusion of **Main Lighting (a)** in failed episodes suggests it might be a default "always on" device, but this conflicts with the task's failure, so its status is unresolved.

**Applicability:**  
This skill applies to training sessions (`training = true`) with remote attendees (`remote_attendees = true`) and breakout groups (`breakout_groups = true`). It does not address cases where `presentation = true` or `large_meeting = true`.  

**Citations:**  
- Episode R14: Enabled devices `d`, `f`, `b`, `e` received rewards (1), while `y`, `c`, `a` did not (0). Final task failure indicates over-inclusion.
</trajectory_skill>