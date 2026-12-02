

**Skill: Device Setup Based on Booking Attributes**  
**Rules:**  
1. **Breakout Groups (true):** Ensure devices **a** and **b** are on.  
2. **Training (true):** Turn on devices **c**, **e**, and **f**.  
3. **Large Meeting (true):** Turn on device **d**.  
4. **Remote Attendees (true):** Ensure devices **a** and **b** are on (already covered by breakout groups if applicable).  
5. **Presentation (true):** Turn on devices **a**, **b**, and **c**.  

**Applicability:**  
- **Breakout Groups** directly require **a** and **b** to be on.  
- **Training** and **Presentation** add devices **c**, **e**, **f** (for training) or **a**, **b**, **c** (for presentation).  
- **Large Meeting** adds **d**.  
- **Remote Attendees** align with breakout groups (a/b on) but may require additional checks.  

**Unresolved Cases:**  
- **R01** (breakout groups true, training false): Only **a**, **b**, and **f** are on. **f** may be on due to breakout groups, but rules don’t explicitly cover this.  
- **R04** (training and breakout groups true): **e** and **f** are on, but **c** and **d** are not. This suggests **c** and **d** may not always be required.  

**Example Execution:**  
For a booking with **breakout_groups: true**, **training: true**, **large_meeting: true**:  
- Turn on **a**, **b** (breakout groups).  
- Turn on **c**, **e**, **f** (training).  
- Turn on **d** (large meeting).  
- Final on list: **a**, **b**, **c**, **d**, **e**, **f**.  

**Note:** This skill combines observed patterns from successful cases, prioritizing breakout groups and training attributes. Resolutions for conflicting cases (e.g., R01) remain unresolved and require further evidence.