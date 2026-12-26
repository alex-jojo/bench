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

<trajectory_skill id="R04">


### Provisional Skill for Instance R04

**Supported Rules:**
- **Enable Video Conferencing Terminal (d)** when `remote_attendees` is true (observed in R04, step 1).
- **Enable Main Lighting (a)** and **Door Occupancy Sign (b)** when `large_meeting` is true (observed in R04, steps 2–3).
- **Enable Lectern Amplification (e)** when `large_meeting` is true (observed in R04, step 4), though this may also depend on untested factors (e.g., presence of a speaker or AV setup).

**Applicability:**
- Devices **d, a, b, e** are required when `large_meeting` and `remote_attendees` are both true (as in R04). No evidence links these devices to `presentation`, `training`, or `breakout_groups` in this case.

**Unresolved Alternatives:**
- The inclusion of **e (Lectern Amplification)** is not directly explained by the observed attributes (`presentation` is false). This may depend on other untested conditions (e.g., group size requiring audio support regardless of presentation status).

**Citations:**
- R04: `remote_attendees` = true, `large_meeting` = true, `training` = false, `presentation` = false, `breakout_groups` = false.
- Enabled devices: `d`, `a`, `b`, `e` (task_success = true).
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

<trajectory_skill id="R19">


### Provisional Skill for Instance R19

**Supported Rules:**
- **Enable video conferencing terminal (d)** if `remote_attendees` is true.  
  *Evidence:* Enabled `d` (reward +1), and `remote_attendees` was explicitly stated in the request.  
- **Enable projector (c)** and **lectern amplification (e)** if `presentation` is true.  
  *Evidence:* Both were enabled with rewards (+1 each), and `presentation` was confirmed in the request.  
- **Enable door occupancy sign (b)** if `large_meeting` is true.  
  *Evidence:* Enabled `b` (reward +1), and `large_meeting` was explicitly stated.  

**Unresolved Cases:**  
- **Main lighting (a)** was enabled (reward +1), but its inclusion may be **untested**. The outcome failure suggests it might be **unnecessary** or **context-dependent**, as the final list included it but the task failed.  
- **Decorative lights (y)** and **shared whiteboard link (f)** were enabled but **not rewarded** (0), indicating they were **excluded** by the policy.  

**Untested Possibilities:**  
- Whether `a` (main lighting) is required by default or only in specific conditions (e.g., low ambient light).  
- Whether `f` (shared whiteboard) is ever required for non-training sessions.  

**Excluded Alternatives:**  
- `y` (decorative lights) is **never required** in this context, as the request made no mention of aesthetics.  
- `f` (shared whiteboard) is **not required** for regular meetings without training.  

**Conclusion:**  
For large meetings with remote attendees and presentations, enable `d`, `c`, `e`, and `b`. Avoid `y` and `f`. The status of `a` (main lighting) remains unresolved and requires further testing.  

**Citations:**  
- Trajectory R19: Enabled `d`, `e`, `b`, `c` with rewards +1; `a` enabled with reward +1, but task failed.  
- Policy: Devices are evaluated based on attributes, not assumptions.
</trajectory_skill>