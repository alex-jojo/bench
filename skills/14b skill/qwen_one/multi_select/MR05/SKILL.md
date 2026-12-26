

### Skill: Device Enablement Based on Booking Attributes

#### **Supported Rules and Applicability**
1. **Base Requirement**:  
   - **Always enable `a` (Main lighting)** and **`b` (Door occupancy sign)**.  
   - *Evidence*: All successful episodes (e.g., R02, R04, R05, R07, R14, R15, R19) include `a` and `b`. Episodes missing these (e.g., R03, R10) failed.

2. **Conditional Requirements**:  
   - **Enable `c` (Projector)** if **presentation** is true.  
     - *Evidence*: R02 (presentation), R04 (presentation), R07 (presentation), R09 (presentation), R17 (presentation).  
   - **Enable `d` (Video conferencing terminal)** if **remote_attendees** is true.  
     - *Evidence*: R05 (remote), R07 (remote), R15 (remote), R17 (remote).  
   - **Enable `e` (Lectern amplification)** if **training** is true.  
     - *Evidence*: R03 (training), R06 (training), R15 (training), R19 (training).  

3. **Breakout Groups**:  
   - No specific device is consistently required for **breakout_groups**.  
     - *Evidence*: R14 (breakout_groups, training) succeeded with `a`, `b`, `e`; R17 (breakout_groups, training, presentation) enabled `f` (Shared whiteboard link) but succeeded. This suggests `f` is not strictly required, though it may be optional.  

4. **Exclusions**:  
   - **Avoid enabling `x` (Background music)** or **`y` (Decorative lights)** unless explicitly required (e.g., R13 enabled `y` and failed).  
   - **Avoid enabling `f` (Shared whiteboard link)** unless presentation and breakout_groups are both true (R17 succeeded with `f`, but R04 (presentation + breakout_groups) succeeded without `f`).  

#### **Unresolved Cases**  
- **`f` (Shared whiteboard link)**: Its requirement is unclear. While R17 (presentation + breakout_groups + training) included `f`, R04 (presentation + breakout_groups) succeeded without it. This may indicate `f` is optional or context-dependent.  
- **`x` (Background music)**: Enabled in R01 (failed) and R13 (failed), suggesting it is unnecessary.  

#### **Implementation**  
For any booking:  
1. Enable `a` and `b` first.  
2. Add `c`, `d`, or `e` based on the presence of **presentation**, **remote_attendees**, or **training**.  
3. Avoid enabling `x`, `y`, or `f` unless explicitly required by the scenario (not supported by evidence).  
4. Confirm readiness only when the on-list matches the required devices.  

**Cited Trajectories**:  
- **R02, R04, R05, R07, R14, R15, R19**: Validate base and conditional rules.  
- **R03, R10**: Highlight failure due to missing `a` or `b`.  
- **R17**: Suggests `f` may be optional but not strictly required.