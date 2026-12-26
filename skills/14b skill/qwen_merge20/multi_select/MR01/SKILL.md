

# Device Configuration Skill for Booking Setup

## Application Procedure
1. **Analyze the request** to determine the truth values of the five attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Enable devices** one at a time using `enable_device(device)` based on the rules below.
3. **Confirm readiness** with `ready()` only when the enabled devices exactly match the required set (no extra or missing devices).

---

## Conditional Rules

### **Always Required Devices**
- **`a` (Main lighting)**  
  - **Condition:** `large_meeting = true` (confirmed in R02, R03, R04, R07, R10, R12, R13, R17, R19, R20)  
  - **Exception:** Not required for `large_meeting = false` (e.g., R15, R18, R20).

- **`b` (Door occupancy sign)**  
  - **Condition:** `large_meeting = true` (R02, R03, R04, R07, R10, R12, R13, R17, R19, R20)  
  - **Exception:** Not required for `large_meeting = false` (R15, R18, R20).

- **`d` (Video conferencing terminal)**  
  - **Condition:** `remote_attendees = true` (R01, R03, R04, R07, R09, R11, R14, R16, R17, R19, R20)  
  - **Exception:** Not required for `remote_attendees = false` (R05, R06, R08, R10, R13, R15, R18).

- **`e` (Lectern amplification)**  
  - **Condition:** `training = true` (R01, R03, R05, R07, R10, R11, R14, R16, R17, R18, R19, R20)  
  - **Exception:** Not required for `training = false` (R02, R06, R08, R09, R13, R15, R20).

- **`c` (Projector)**  
  - **Condition:** `presentation = true` (R01, R03, R07, R09, R11, R13, R14, R17, R19, R20)  
  - **Exception:** Not required for `presentation = false` (R02, R05, R06, R08, R10, R15, R16, R18).

- **`f` (Shared whiteboard link)**  
  - **Condition:** `breakout_groups = true` (R01, R07, R14, R17, R19)  
  - **Exception:** Not required for `breakout_groups = false` (R02, R03, R04, R05, R06, R08, R10, R11, R13, R15, R16, R18, R20).

---

## Unresolved Cases

1. **`a` (Main lighting):**  
   - **Conflict:** Some episodes (e.g., R15) show `a` enabled but not rewarded, suggesting it might be optional for `large_meeting = false`.  
   - **Uncertainty:** Is `a` required for all sessions, or only when `large_meeting = true`? No definitive evidence.

2. **`e` (Lectern amplification):**  
   - **Conflict:** Enabled in R18 (training = true, breakout_groups = true) but not explicitly tied to `training` or `breakout_groups`.  
   - **Uncertainty:** Is `e` required for `training = true` alone, or only when combined with other attributes?

3. **`f` (Shared whiteboard link):**  
   - **Conflict:** Enabled in R14 (breakout_groups = true, training = true) but not in R17 (breakout_groups = true, no training).  
   - **Uncertainty:** Is `f` required for `breakout_groups = true` regardless of other attributes?

4. **`x` (Background music) and `y` (Decorative lights):**  
   - **Excluded:** Never required in any observed case (R01–R20), but no explicit policy rules them out.

---

## Policy Constraints

- **Device Requirements:** Up to two attributes may determine a device's necessity (e.g., `large_meeting` and `breakout_groups` for `a` and `f`).
- **Exact Match:** Only the required devices must be enabled; extra or missing devices cause failure.
- **Rewards:** A reward of 1 confirms a device is required; 0 indicates it is not.

---

## Example Workflow

**Request Attributes:**  
- `presentation = true`  
- `remote_attendees = true`  
- `training = false`  
- `large_meeting = false`  
- `breakout_groups = false`

**Enabled Devices:**  
- `c` (Projector)  
- `d` (Video conferencing terminal)  
- `a` (Main lighting)  
- `b` (Door occupancy sign)  
- `e` (Lectern amplification)  

**Result:**  
- **Failure:** `a` and `b` are not required for `large_meeting = false`.  
- **Correct Set:** `c`, `d`, `e` (if `training = true` or `presentation = true`).  

---

## Final Notes
- This skill reflects **observed patterns** from 20 episodes, not universal rules.  
- **Test edge cases** (e.g., `large_meeting = true` without `presentation`) to confirm device requirements.  
- **Avoid assumptions:** Device names do not directly indicate necessity.