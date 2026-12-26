

### Reusable Skill: Room Setup Based on Booking Attributes

#### **Supported Rules**
1. **Device 'a'**:  
   - **On** if **presentation**, **training**, or **breakout_groups** is **true**.  
   - **Off** otherwise.  
   - *Evidence*: R01 (breakout_groups true → 'a' on), R04 (training true → 'a' on), R09 (presentation true → 'a' on), R10 (training true → 'a' on).  

2. **Device 'b'**:  
   - **On** if **presentation**, **training**, or **breakout_groups** is **true**.  
   - **Off** otherwise.  
   - *Evidence*: R01 (breakout_groups true → 'b' on), R04 (training true → 'b' on), R09 (presentation true → 'b' on), R10 (training true → 'b' on).  

3. **Device 'c'**:  
   - **On** if **training** is **true**.  
   - **Off** otherwise.  
   - *Evidence*: R03 (training true → 'c' on), R04 (training true → 'c' on), R08 (training true → 'c' on), R12 (training true → 'c' on), R13 (training true → 'c' on).  

4. **Device 'd'**:  
   - **On** if **large_meeting** or **remote_attendees** is **true**.  
   - **Off** otherwise.  
   - *Evidence*: R05 (large_meeting and remote_attendees true → 'd' on), R08 (large_meeting and remote_attendees true → 'd' on), R09 (large_meeting true → 'd' on), R16 (large_meeting true → 'd' on).  

5. **Device 'e'**:  
   - **On** if **large_meeting** or **remote_attendees** is **true**.  
   - **Off** otherwise.  
   - *Evidence*: R05 (large_meeting and remote_attendees true → 'e' on), R08 (large_meeting and remote_attendees true → 'e' on), R17 (remote_attendees true → 'e' on).  

6. **Device 'f'**:  
   - **On** if **breakout_groups** is **true**.  
   - **Off** otherwise.  
   - *Evidence*: R01 (breakout_groups true → 'f' on), R04 (breakout_groups true → 'f' on), R05 (breakout_groups true → 'f' on), R10 (breakout_groups true → 'f' on), R13 (breakout_groups true → 'f' on).  

---

#### **Unresolved Cases**
- **Device 'd' in R09**:  
  - *Booking*: large_meeting true, presentation true, breakout_groups false.  
  - *Expected*: 'd' should be on (large_meeting true).  
  - *Observed*: 'd' was turned off in the final state.  
  - *Possible Cause*: Conflicting rules or exceptions when breakout_groups is false.  

- **Device 'c' in R09**:  
  - *Booking*: training false, presentation true.  
  - *Expected*: 'c' should be off (training false).  
  - *Observed*: 'c' was turned on.  
  - *Possible Cause*: Unintended rule application or initial state influence.  

---

#### **Application**
For a new booking, evaluate the attributes and set devices accordingly. If conflicts arise (e.g., 'd' in R09), prioritize the most consistent rule or revisit the policy. Always verify the final state with `ready()` after adjustments.