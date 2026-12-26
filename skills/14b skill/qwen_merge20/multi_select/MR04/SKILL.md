

# Device Configuration Skill for Booking Setup

## Application Procedure
1. **Initialize all devices off** (default state).
2. **Enable devices sequentially** based on the following conditional rules.
3. **Confirm readiness** with `ready()` only when the on-list matches the required devices exactly.

---

## Conditional Rules

### Always Required
- **Device a (Main lighting)**  
  - **Always on** for any session (baseline requirement).  
  - *Evidence*: Enabled in all successful episodes, including small meetings, large groups, and training sessions.

---

### Attribute-Driven Requirements

| Attribute | Required Device(s) | Notes |
|----------|--------------------|-------|
| **remote_attendees = true** | `d` (Video conferencing terminal) |  
  - *Evidence*: Enabled in R06, R07, R15, R19.  
  - *Exception*: Not required when `remote_attendees = false` (see R04, R11).  

| **presentation = true** | `c` (Projector) |  
  - *Evidence*: Enabled in R06, R15, R19.  
  - *Exception*: Not required if no presentation is planned (see R04, R11).  

| **training = true** | `e` (Lectern amplification) |  
  - *Evidence*: Enabled in R05, R07, R15, R16.  
  - *Exception*: Not required if no training is planned (see R04, R11).  

| **breakout_groups = true** | `f` (Shared whiteboard link) |  
  - *Evidence*: Enabled in R05, R12, R18.  
  - *Exception*: Not required if no breakout groups are planned (see R04, R11).  

| **large_meeting = true** | `b` (Door occupancy sign) |  
  - *Evidence*: Enabled in R03, R09, R11, R14, R19.  
  - *Exception*: Not required if `large_meeting = false` (see R01, R04).  

---

## Unresolved Cases
1. **Device d (Video conferencing terminal)**  
   - *Conflict*: Enabled in R05 (training = true, remote_attendees = false) and R16 (training = true, remote_attendees = false), but excluded in R04 (remote_attendees = false).  
   - *Uncertainty*: Is `d` required for **training** or **presentation** regardless of remote attendance?  

2. **Device a (Main lighting)**  
   - *Conflict*: Enabled in all episodes, but R04 and R11 suggest it may be context-dependent.  
   - *Uncertainty*: Is lighting always required, or is it conditional on other factors (e.g., time of day)?  

3. **Device e (Lectern amplification)**  
   - *Conflict*: Enabled in R05 (training = true), R16 (training = true), but excluded in R11 (training = true, remote_attendees = false).  
   - *Uncertainty*: Is `e` required for **training** or only when combined with other attributes (e.g., presentation)?  

4. **Device f (Shared whiteboard link)**  
   - *Conflict*: Enabled in R12 (breakout_groups = true, presentation = true), but not required in R16 (breakout_groups = false).  
   - *Uncertainty*: Is `f` required for **breakout_groups** alone or only with **presentation**?  

---

## Excluded Possibilities
- **Devices x (Background music)** and **y (Decorative lights)** are **never required** in observed episodes.  
- **Device c (Projector)** is **not required** when `presentation = false` (see R04, R11).  
- **Device b (Door occupancy sign)** is **not required** when `large_meeting = false` (see R01, R04).  

---

## Policy Notes
- **Names do not imply requirements**: A projector (c) is not required for **training** or **breakout groups** unless `presentation = true`.  
- **Avoid assumptions**: Do not enable devices based solely on attribute names (e.g., do not assume `d` is needed for **training** without testing).  

---

## Final Validation
- **Confirm readiness** only when the on-list includes **exactly** the required devices (no additions or omissions).  
- **Failed submissions** indicate the current on-list is invalid for the observed case. Use rewards and task_success to refine future configurations.