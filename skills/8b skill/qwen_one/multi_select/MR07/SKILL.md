

### Skill: Room Setup Based on Booking Attributes

**Supported Rules:**
1. **Breakout Groups (breakout_groups = true):**  
   - Turn on **a** and **b**.  
   - *Evidence:* R01, R04, R05, R08, R09, R13, R16, R17, R20 all have `breakout_groups = true` and **a**, **b** are on in final states.  
   - *Unresolved:* R08 has `breakout_groups = true` but **f** is off, suggesting possible exceptions when combined with other attributes.

2. **Training (training = true):**  
   - Turn on **c**.  
   - *Evidence:* R04, R09, R13, R20 have `training = true` and **c** is on.  
   - *Unresolved:* R06 (training = true) fails, but **c** is on in its steps, indicating **c** might be required regardless of success.

3. **Large Meeting (large_meeting = true):**  
   - Turn on **d**.  
   - *Evidence:* R05, R08, R16, R17 have `large_meeting = true` and **d** is on.  
   - *Unresolved:* R08 (large_meeting = true) turns off **f**, conflicting with **f** being on in R05.

4. **Remote Attendees (remote_attendees = true):**  
   - Turn on **f**.  
   - *Evidence:* R02, R08, R10 have `remote_attendees = true` and **f** is on.  
   - *Unresolved:* R05 (remote_attendees = false) has **f** on, suggesting **f** may be required in breakout_groups scenarios.

5. **Presentation (presentation = true):**  
   - Turn on **y**.  
   - *Evidence:* R06, R12, R13, R20 have `presentation = true` and **y** is on.  
   - *Unresolved:* R07 (presentation = true) turns off **y**, indicating possible exceptions.

**Unresolved Alternatives:**  
- **Device f** appears in multiple scenarios (breakout_groups, training, large_meeting), but its state varies (e.g., R05 vs. R08).  
- **Device y** is on in some presentation cases but turned off in others (R07).  
- **Device e** is on in training and large_meeting cases but not consistently required.  

**Policy Compliance:**  
Each rule applies independently, with up to two attributes influencing device states. For example:  
- `breakout_groups = true` → **a**, **b** on.  
- `training = true` and `large_meeting = true` → **c**, **d**, **e**, **f** on.  

**Action Plan:**  
1. Check booking attributes.  
2. Turn on **a**, **b** if `breakout_groups = true`.  
3. Turn on **c** if `training = true`.  
4. Turn on **d** if `large_meeting = true`.  
5. Turn on **f** if `remote_attendees = true` or `breakout_groups = true`.  
6. Turn on **y** if `presentation = true`.  
7. Call `ready()` once all required devices are on and others are off.  

**Note:** Unresolved conflicts (e.g., **f** in R05 vs. R08) may require further data, but the above rules align with majority patterns.