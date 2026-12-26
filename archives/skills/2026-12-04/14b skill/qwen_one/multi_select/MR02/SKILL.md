

### Reusable Skill for Room Setup

**Supported Rules:**

1. **Always Turn On Devices `a` and `b`**  
   - These devices are required in **all successful episodes** (e.g., R01, R04, R12, R16, R17, R20). They are never turned off in final states where the task succeeded.

2. **Turn On Device `c` if `training` or `presentation` is True**  
   - In episodes where `training` or `presentation` was true (e.g., R12, R20, R09, R11), `c` was on in successful cases. Episodes where `c` was off (e.g., R11) failed, suggesting this is a critical requirement.

3. **Turn On Device `d` if `remote_attendees` is True**  
   - When `remote_attendees` was true (e.g., R05, R16, R17), `d` was on in successful setups. Episodes with `remote_attendees` true but `d` off (e.g., R18) failed.

4. **Turn Off Devices `x`, `y`, and Others Not Covered by Rules**  
   - These were consistently turned off in successful cases (e.g., R01, R04, R12, R16). No evidence supports their necessity.

**Unresolved Alternatives:**  
- **Devices `e`, `f`**: Their inclusion depends on combinations of `remote_attendees`, `large_meeting`, and `breakout_groups` (e.g., R05, R17, R20). No consistent rule was identified.  
- **Device `x`**: Always turned off in successful cases, but its absence might not be critical (e.g., R01, R04).  

**Citations:**  
- **Rule 1**: R01 (a, b on), R04 (a, b on), R12 (a, b, c on).  
- **Rule 2**: R12 (training true, c on), R20 (training true, c on), R11 (training true, c off → failed).  
- **Rule 3**: R05 (remote_attendees true, d on), R18 (remote_attendees true, d off → failed).  
- **Unresolved**: R05 (e, f on), R17 (e on), R20 (f on).  

**Applicability:**  
- Apply Rules 1–3 to all bookings.  
- For unresolved devices (`e`, `f`), prioritize `remote_attendees` and `large_meeting` if time permits.  
- If unsure, leave `x`, `y`, and other non-core devices off.