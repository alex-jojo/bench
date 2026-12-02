

### Reusable Skill for Room Setup

**Supported Rules:**
1. **Breakout Groups (True):** Turn on **a** and **b**.  
   - *Evidence:* R01, R04, R05, R09, R10, R13, R15, R16, R17, R19, R20 all show **a** and **b** on when `breakout_groups` is true.  
   - *Counterexample:* R03 (training true, breakout_groups true) also turned on **a** and **b**, but task failed due to other factors (e.g., device **y** not handled).  

2. **Training (True):** Turn on **c** and **e**.  
   - *Evidence:* R02, R03, R09, R10, R13, R14, R16, R18, R19, R20 show **c** and **e** on when `training` is true.  
   - *Counterexample:* R02 failed despite these devices being on, likely due to missing **f** or other constraints.  

3. **Large Meeting (True):** Turn on **d**.  
   - *Evidence:* R02, R04, R06, R09, R10, R13, R14, R16, R17, R19, R20 show **d** on when `large_meeting` is true.  
   - *Counterexample:* R01 (large_meeting false) did not require **d**.  

4. **Remote Attendees (True):** Turn on **d** and **f**.  
   - *Evidence:* R05, R07, R10, R14, R15, R18, R19, R20 show **d** and **f** on when `remote_attendees` is true.  
   - *Counterexample:* R05 (remote_attendees true) required **d** and **f**, but **x** was turned off.  

5. **Presentation (True):** Turn on **c**.  
   - *Evidence:* R02, R06, R09, R11, R12, R13, R14, R16, R17, R18, R19, R20 show **c** on when `presentation` is true.  
   - *Counterexample:* R06 (presentation true) required **c**, but **x** was added unnecessarily.  

**Unresolved Alternatives:**  
- **Device **f**:** Required when `training` or `remote_attendees` is true (e.g., R01, R04, R05).  
- **Device **x**:** Turned off when `remote_attendees` is true (e.g., R05, R07).  
- **Device **y**:** Turned off in some cases (e.g., R03, R07) but not consistently.  

**Action Plan:**  
- Set **a** and **b** if `breakout_groups` is true.  
- Set **c** and **e** if `training` is true.  
- Set **d** if `large_meeting` or `remote_attendees` is true.  
- Set **f** if `remote_attendees` is true.  
- Turn off any initially on devices not required by the above rules.  

**Citations:**  
- R01, R04, R05, R09, R10, R13, R15, R16, R17, R19, R20 (breakout_groups → **a**, **b**).  
- R02, R03, R09, R10, R13, R14, R16, R18, R19, R20 (training → **c**, **e**).  
- R02, R04, R06, R09, R10, R13, R14, R16, R17, R19, R20 (large_meeting → **d**).  
- R05, R07, R10, R14, R15, R18, R19, R20 (remote_attendees → **d**, **f**).  
- R02, R06, R09, R11, R12, R13, R14, R16, R17, R18, R19, R20 (presentation → **c**).