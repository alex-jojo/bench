

**Skill: Room Setup Based on Booking Attributes**  
**Rules:**  
1. **Breakout Groups (true):** Turn on devices **a** and **b**. If applicable, also turn on **f**.  
2. **Large Meeting (true):** Turn on **d**.  
3. **Training (true):** Turn on **c**.  
4. **Remote Attendees (true):** Turn on **e**.  

**Applicability:**  
- **Breakout Groups** consistently require **a** and **b** to be on in successful cases (R01, R04, R05, R13, R20).  
- **Large Meeting** often triggers **d** (R05, R08, R16, R17).  
- **Training** typically requires **c** (R09, R12, R13, R16, R17, R20).  
- **Remote Attendees** may require **e** (R17, R19).  

**Unresolved Cases:**  
- **R04** (breakout_groups, large_meeting, training, remote_attendees true) only turned on **a, b, f**, despite potential requirements for **d, c, e**. This suggests conflicting priorities or exceptions.  
- **R16** (large_meeting false, remote_attendees true) turned on **a, b, c, d** but not **e**, indicating that **e** may not always be required.  

**Policy Enforcement:**  
- Always start with **a** and **b** if breakout_groups is true.  
- Add **f** for breakout_groups, **d** for large_meeting, **c** for training, and **e** for remote_attendees as needed.  
- Adjust based on initial device states and final target states from successful episodes.  

**Example:**  
For a booking with **breakout_groups: true**, **large_meeting: true**, **training: true**, and **remote_attendees: true**, the target devices would be **a, b, d, f, c, e**. Adjust based on initial states (e.g., turn off **x**, **y** if present).  

**Note:** This skill prioritizes common patterns from successful episodes but acknowledges exceptions (e.g., R04) where additional rules may not apply.