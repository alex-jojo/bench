

### Reusable Skill: Room Setup Based on Booking Attributes

**Supported Rules:**
1. **Breakout Groups (true):**  
   - Turn on **a**, **b**, and **f**.  
   - *Evidence:* R01 (breakout_groups true → a, b, f on), R09 (breakout_groups true → a, b, f on in final state).  
   - *Counterexample:* R08 (breakout_groups true, but f is off; however, training may override this rule).

2. **Training (true):**  
   - Turn on **d** and **e**.  
   - *Evidence:* R04 (training true → d, e on), R05 (training false → d, e off).  
   - *Counterexample:* R08 (training true, but f is off; large_meeting may require f).

3. **Large Meeting (true):**  
   - Turn on **d**, **e**, and **f**.  
   - *Evidence:* R04 (large_meeting true → d, e, f on), R05 (large_meeting true → d, e, f on).  
   - *Counterexample:* R08 (large_meeting false → d, e on, f off).

4. **Remote Attendees (true):**  
   - Turn on **x** or **y**.  
   - *Evidence:* R03 (remote_attendees true → x/y on in steps), R09 (remote_attendees true → x/y off; but training may override).  
   - *Counterexample:* R05 (remote_attendees false → x/y off).

5. **Presentation (true):**  
   - Turn on **c**.  
   - *Evidence:* R09 (presentation true → c on), R03 (presentation true → c off; but training may override).  
   - *Counterexample:* R03 (presentation true, c off; unresolved).

**Unresolved Cases:**  
- **Training and Large Meeting Overlap:** Conflicts arise when both are true (e.g., R04 vs. R08).  
- **Remote Attendees and Training:** R03 shows remote_attendees true but x/y off, possibly due to training overriding.  
- **Presentation and Training:** R03’s presentation true but c off, suggesting presentation may not always require c.

**Action Plan:**  
- Apply rules sequentially, prioritizing breakout_groups, training, and large_meeting.  
- Use remote_attendees and presentation as secondary triggers.  
- Verify device states after each step to avoid conflicts.  
- If unresolved, default to turning on **a, b, d, e, f** for most setups.  

**Example Workflow:**  
1. Check **breakout_groups** → turn on **a, b, f**.  
2. Check **training** or **large_meeting** → turn on **d, e** (training) or **d, e, f** (large_meeting).  
3. Check **remote_attendees** → turn on **x** or **y**.  
4. Check **presentation** → turn on **c** if needed.  
5. Confirm all devices are on, others off, and call `ready()`.  

**Note:** This skill assumes consistent attribute-device mappings but acknowledges unresolved conflicts in edge cases.