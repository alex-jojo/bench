<trajectory_skill id="R02">


### Skill: Device Configuration for Breakout Groups

**Supported Rules:**
- **Door occupancy sign (b)** is required when the group is small (`large_meeting = false`). This was rewarded in the trajectory (R02), indicating it's necessary for small groups.
- **Main lighting (a)** is required in all cases, as it was rewarded and included in the final on-list.
- **Lectern amplification (e)** is required when breakout groups are used (`breakout_groups = true`). It was rewarded and included in the final on-list.
- **Projector (c)** is **not** required when no presentation is planned (`presentation = false`). Enabling it in R02 earned 0 reward, suggesting it is unnecessary here.

**Unresolved Alternatives:**
- **Shared whiteboard link (f)** may be required for breakout groups, but this was not tested in R02 (not enabled). The failure in R02 could stem from missing `f` or including `c`, but evidence is insufficient to confirm either.
- **Video conferencing terminal (d)** is not required when `remote_attendees = false` (as in R02), but this was not explicitly tested.

**Excluded Possibilities:**
- **Background music (x)** and **Decorative lights (y)** are never required in this context, as they were not enabled or rewarded in R02.

**Applicability:**
- This rule applies to small in-person meetings with breakout groups and no presentation. For other scenarios (e.g., large meetings, remote attendees), additional testing is required.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill for Device Configuration

**Supported Rules:**
- **Always Required:**  
  - `a` (Main lighting) – Enabled with reward 1, critical for basic room function.  
  - `b` (Door occupancy sign) – Enabled with reward 1, necessary to indicate room usage.  
  - `c` (Projector) – Enabled with reward 1, required for training sessions (even without a presentation).  
  - `d` (Video conferencing terminal) – Enabled with reward 1, mandatory for `remote_attendees = true`.  
  - `e` (Lectern amplification) – Enabled with reward 1, essential for training sessions.  

- **Never Required:**  
  - `y` (Decorative lights) – Enabled in this episode but **excluded** due to failure. No reward for enabling `y`, and its inclusion caused the final list to be invalid.  

**Unresolved Alternatives:**  
- `f` (Shared whiteboard link) – Not enabled in this episode. No evidence confirms or rules out its necessity for training sessions without explicit mention in the request.  

**Applicability:**  
This rule applies when:  
- `training = true`  
- `remote_attendees = true`  
- `large_meeting = false`  
- `presentation = false`  
- `breakout_groups = false`  

**Cited Trajectory:**  
- Episode `R05` confirms `a, b, c, d, e` are required, while `y` is excluded. The failure occurred due to the inclusion of `y`, which was not rewarded and invalidated the final list.  

**Note:** A single episode cannot establish universal rules. Alternative explanations (e.g., `f` being required in some training contexts) remain possible.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill for Instance R06

**Supported Rules**  
- **Always required**:  
  - `a` (Main lighting): Enabled in this case and likely required for visibility in any session.  
  - `b` (Door occupancy sign): Activated here to indicate room usage, possibly mandatory for all bookings.  

- **Conditionally required (based on attributes)**:  
  - `d` (Video conferencing terminal): Enabled despite `remote_attendees=false` and `presentation=false`, suggesting it is required for **breakout_groups=true** (training session with group splits).  

**Unresolved Alternatives**  
- **Untested possibilities**:  
  - Whether `d` is required solely for breakout groups (not for remote attendees or presentations).  
  - If `e` (Lectern amplification) or `f` (Shared whiteboard link) might be required for training sessions but were omitted here.  

- **Excluded by evidence**:  
  - Devices like `c` (Projector) or `x` (Background music) are not required in this case, as they were not enabled and the task succeeded.  

**Applicability**  
This rule applies to **training sessions with breakout groups** (`training=true` and `breakout_groups=true`), even when `remote_attendees=false`. The inclusion of `d` suggests a policy where breakout groups necessitate video conferencing infrastructure, regardless of remote attendance.  

**Citations**  
- Trajectory R06: Enabled `a`, `b`, `d` for a training session with breakout groups (`large_meeting=false`, `presentation=false`). Task success confirms these devices were required.  
- No evidence for `c`, `e`, or `f` in this scenario.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill for Instance R07

**Supported Rules:**
- **When** a training session includes a presentation and breakout groups, and all attendees are in person (i.e., `training=true`, `presentation=true`, `breakout_groups=true`, `remote_attendees=false`), **then** the required devices are:  
  - `a` (Main lighting)  
  - `b` (Door occupancy sign)  
  - `c` (Projector)  
  - `d` (Video conferencing terminal)  

**Evidence from Trajectory R07:**  
- The initial request explicitly states `training=true`, `presentation=true`, `breakout_groups=true`, and `remote_attendees=false`.  
- The successful final on-list includes devices `a`, `b`, `c`, and `d`, earning `task_success=true`.  
- Each of these devices was enabled with a reward of `1`, confirming their inclusion in the required set for this configuration.  

**Unresolved Alternatives:**  
- The inclusion of `d` (Video conferencing terminal) when `remote_attendees=false` remains unexplained by the observed attributes. This could suggest an untested rule (e.g., breakout groups require video conferencing even for in-person attendees) or a policy unrelated to remote attendance.  
- The necessity of `a` (Main lighting) and `b` (Door occupancy sign) is not directly tied to any stated attribute (e.g., `large_meeting=false`, `presentation=true`). These may be baseline requirements for all meetings, but this cannot be confirmed from a single example.  

**Excluded Possibilities:**  
- The evidence rules out the need for `e` (Lectern amplification), `f` (Shared whiteboard link), `x` (Background music), or `y` (Decorative lights) in this specific scenario. These devices were not enabled, and the task succeeded without them.  

**Note:** This skill applies only to the observed configuration. Other attribute combinations (e.g., `remote_attendees=true`, `large_meeting=true`) may require different device sets and must be tested separately.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill for Instance R14

**Supported Rules (Established by Observations):**  
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in R14).  
- **Projector (c)** is required when `presentation` is true (observed in R14).  
- **Shared whiteboard link (f)** is required when `breakout_groups` is true (observed in R14).  
- **Door occupancy sign (b)** is required when `large_meeting` is true (observed in R14).  
- **Main lighting (a)** was enabled in this case, but its necessity is unresolved (could be context-dependent or coincidental).  

**Excluded Possibilities (Ruled Out by Evidence):**  
- **Lectern amplification (e)**, **background music (x)**, and **decorative lights (y)** are not required in this scenario (not enabled in R14).  

**Unresolved Alternatives:**  
- The role of **main lighting (a)** remains ambiguous. Its inclusion in R14 may be due to `large_meeting` or another untested condition.  
- No evidence confirms whether `large_meeting` universally requires `b` and `a`, or if these are context-specific.  

**Applicability:**  
This skill applies to bookings with `remote_attendees`, `presentation`, `breakout_groups`, and `large_meeting` attributes. It does not address cases where `training` is true or other combinations of attributes.  

**Citations:**  
- Trajectory R14: Devices `a`, `b`, `c`, `d`, `f` were enabled and confirmed as correct.  
- Policy: Attributes (e.g., `remote_attendees`, `presentation`) directly correlate with specific devices in this case.
</trajectory_skill>