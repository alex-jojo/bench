

```markdown
# Skill: Device Enablement for MR10 Benchmark

## Application Procedure
1. **Enable Devices**: Use `enable_device(device)` to activate required devices one at a time. 
2. **Confirm Readiness**: After enabling all required devices, call `ready()` to finalize the setup. 
3. **Validation**: The on-list must contain **exactly** the required devices for the task to succeed. Missing or extra devices cause failure.

---

## Conditional Rules
### **Required Devices by Attribute**
- **Video Conferencing Terminal (d)**  
  - Required **if** `remote_attendees = true`.  
  - Always required for **training + remote_attendees** (R13, R15, R16).  
  - **Excluded if** `remote_attendees = false` (R14, R18).  

- **Main Lighting (a)**  
  - Required **if**:  
    - `large_meeting = true` (R01, R06, R08, R10, R13, R15, R16).  
    - `training = true` (R02, R07, R12, R13, R16, R17).  
    - `presentation = true` (R11, R16).  

- **Door Occupancy Sign (b)**  
  - Required **if**:  
    - `large_meeting = true` (R01, R04, R06, R08, R10, R13, R15, R16).  
    - `training = true` (R12, R13, R15, R16, R18).  
    - `remote_attendees = true` (R01, R02, R03, R04, R07, R10, R11, R13).  
  - **Excluded if** `remote_attendees = false` and `large_meeting = false` (R14, R18).  

- **Lectern Amplification (e)**  
  - Required **if**:  
    - `training = true` (R02, R12, R13, R15, R16, R17).  
    - `presentation = true` (R12, R13, R16, R20).  
  - **Excluded if** `training = false` and `presentation = false` (R05, R09, R14).  

- **Projector (c)**  
  - Required **if** `presentation = true` (R03, R04, R06, R11, R16, R20).  
  - **Excluded if** `presentation = false` (R02, R05, R09, R14).  

- **Shared Whiteboard Link (f)**  
  - Required **if**:  
    - `breakout_groups = true` (R02, R05, R09, R10, R13, R15, R18, R20).  
    - `training = true` (R02, R13, R16, R18).  
  - **Excluded if** `breakout_groups = false` and `training = false` (R01, R04, R07, R14).  

- **Background Music (x)** and **Decorative Lights (y)**  
  - **Never required** (R03, R05, R09, R14, R16, R18, R20).  

---

## Unresolved Cases
1. **Door Occupancy Sign (b)**:  
   - Required for `training = true` when `remote_attendees = false` (R15, R18).  
   - Policy ambiguity: Could depend on room occupancy status or be a default for all training sessions.  

2. **Lectern Amplification (e)**:  
   - Required for `presentation = true` in some cases (R12, R13, R16, R20), but not explicitly tied to `training = true` in all scenarios (R03, R04).  

3. **Main Lighting (a)**:  
   - Required for `large_meeting = true` and `training = true`, but its necessity for `presentation = true` is inferred (R11, R16).  

4. **Shared Whiteboard Link (f)**:  
   - Required for `training = true` in some cases (R02, R13, R16, R18), but not universally confirmed.  

5. **Video Conferencing Terminal (d)**:  
   - Enabled in `training = true` scenarios with `remote_attendees = false` (R15), suggesting potential policy ambiguity.  

---

## Policy Notes
- **Device Dependencies**: Some devices (e.g., `d`, `f`, `e`) may be required by **multiple attributes** (e.g., `training + remote_attendees`).  
- **Exclusions**: Devices like `x` and `y` are **never required** in any observed case.  
- **Conflict Resolution**: If two rules appear to conflict, check if they apply under different conditions. For example, `d` is required for `remote_attendees = true`, but not for `remote_attendees = false`.  
- **Historical Evidence**: A failed submission only invalidates the outcome for the observed case. Use only confirmed rewards (e.g., `reward = 1`) to validate device necessity.  
```