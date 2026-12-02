

## Room Setup Skill for Instance MR03

### Application Procedure
1. **Evaluate Booking Attributes**: Assess the current booking's attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Determine Device States**: Apply the conditional rules below to decide whether each device should be **on** or **off**.
3. **Execute Device Changes**: Use `set_device(device, on)` to adjust switches one at a time, observing the updated `on-list` after each action.
4. **Call `ready()`**: When all required devices are on and all others are off, call `ready()` to confirm the room is ready.

---

### Conditional Rules

#### **Device a**
- **On** if:  
  - `presentation` and `training` are both true (R07, R12, R13).  
  - `remote_attendees` and `training` are both true (R11).  
  - `breakout_groups` and `large_meeting` are both true (R05).  
- **Off** otherwise.  

#### **Device b**
- **On** if:  
  - `presentation` and `training` are both true (R07, R12, R13).  
  - `remote_attendees` and `training` are both true (R11).  
  - `breakout_groups` and `large_meeting` are both true (R05).  
- **Off** otherwise.  

#### **Device c**
- **On** if:  
  - `presentation` and `training` are both true (R07).  
  - `presentation` and `large_meeting` are both true (R09).  
  - `presentation`, `remote_attendees`, and `large_meeting` are all true (R17).  
- **Off** if:  
  - `training` and `breakout_groups` are both true (R03, R04).  
  - `training`, `large_meeting`, and `breakout_groups` are all true (R06).  
  - `breakout_groups` and `large_meeting` are both true (R05).  

#### **Device d**
- **On** if:  
  - `training` and `breakout_groups` are both true (R03, R04).  
  - `training`, `large_meeting`, and `breakout_groups` are all true (R06).  
  - `breakout_groups` and `large_meeting` are both true (R05).  
  - `presentation` and `training` are both true (R12).  
  - `presentation`, `remote_attendees`, and `large_meeting` are all true (R17).  
- **Off** if:  
  - `large_meeting` is true and `breakout_groups` is false (R19).  

#### **Device e**
- **On** if:  
  - `breakout_groups` and `large_meeting` are both true (R05).  
  - `presentation` and `large_meeting` are both true (R09).  
  - `presentation`, `remote_attendees`, and `large_meeting` are all true (R17).  
- **Off** otherwise.  

#### **Device f**
- **On** if:  
  - `breakout_groups` is true (R01).  
  - `breakout_groups` and `large_meeting` are both true (R05).  
  - `presentation`, `training`, and `breakout_groups` are all true (R13).  
- **Off** if:  
  - `training` and `breakout_groups` are both true (R03, R06).  
  - `training`, `large_meeting`, and `breakout_groups` are all true (R06).  

#### **Device x**
- **On** if:  
  - `remote_attendees` is true and `breakout_groups` is false (R02).  
- **Off** if:  
  - `breakout_groups` is true (R01, R20).  
  - `presentation` and `remote_attendees` are both true (R16).  

#### **Device y**
- **Off** if:  
  - `breakout_groups` is true (R01, R03, R04).  
  - `training` and `breakout_groups` are both true (R03, R04).  
  - `training`, `large_meeting`, and `breakout_groups` are all true (R06).  
  - `presentation` and `training` are both true (R07).  
- **On** if:  
  - `presentation`, `remote_attendees`, `training`, and `large_meeting` are all true, and `breakout_groups` is false (R14).  

---

### Unresolved Cases
- **Device x**: Conflicting evidence exists between `remote_attendees` requiring `x` on (R02) and `breakout_groups` requiring `x` off (R01). The correct state when both attributes are true is uncertain.  
- **Device y**: The condition for turning `y` on (R14) may interact with other attributes not tested here.  
- **Device d**: The rule for `large_meeting` requiring `d` off (R19) may not be consistent with other scenarios where `d` is on (R05, R03).  
- **Device c**: The conditions for turning `c` on or off may depend on additional attributes not tested in all cases.  

---

### Notes
- Rules are derived from historical trajectories and prioritize observed task success.  
- Conflicts between attributes (e.g., `remote_attendees` and `breakout_groups`) require further testing to resolve.  
- Always call `ready()` only when the final on-list matches the target state.