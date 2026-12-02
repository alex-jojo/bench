

### Skill: Room Setup Policy Based on Booking Attributes

**Rules and Applicability:**

1. **Always On Devices:**  
   - Devices `a` and `b` must be **on** in all cases.  
   - *Evidence:* All successful episodes (e.g., R01, R04, R12, R13, R16, R17, R20) have `a` and `b` enabled. Failures (e.g., R02, R03, R18) where these were turned off correlate with task failure.

2. **Breakout Groups:**  
   - If `breakout_groups` is **true**, device `f` must be **on**.  
   - If `breakout_groups` is **false**, device `f` must be **off**.  
   - *Evidence:* When `breakout_groups` was true (R01, R04, R13, R20), `f` was on. When false (R12), `f` was off. Failures (e.g., R02) where `f` was on despite `breakout_groups` being false occurred in unsuccessful cases.

3. **Presentation/Training:**  
   - If `presentation` or `training` is **true**, device `c` must be **on**.  
   - *Evidence:* In successful cases (R12, R13, R20) where `presentation` or `training` was true, `c` was on. Failures (e.g., R03) where `training` was true but `c` was off led to task failure.

4. **Remote Attendees:**  
   - If `remote_attendees` is **true**, device `d` must be **on**.  
   - *Evidence:* Successful cases (R05, R16, R17) with `remote_attendees` true had `d` on. Failures (e.g., R18) where `d` was off despite `remote_attendees` being true resulted in task failure.

**Unresolved Alternatives:**  
- **Device `e`, `x`, `y`:** No explicit rules govern these devices. They are typically turned off unless required by unspecified attributes (e.g., `e` was on in R17 with `large_meeting` true but no clear rule links `large_meeting` to `e`).  
- **Large Meetings:** While `large_meeting` is sometimes associated with more devices (e.g., R17), no consistent rule links it to specific devices. Further data would clarify this.

**Implementation:**  
- Turn on `a` and `b`.  
- Set `f` based on `breakout_groups` (on if true, off if false).  
- Set `c` if `presentation` or `training` is true.  
- Set `d` if `remote_attendees` is true.  
- Turn off all other devices.  
- Confirm with `ready()` once the target state is achieved.  

**Cited Trajectories:**  
- R01, R04, R12, R13, R16, R17, R20 (successful cases).  
- R02, R03, R18 (failures due to rule violations).