

### Reusable Skill for Room Setup

**Rules for Device Configuration:**

1. **Device 'a'** is required if **breakout_groups** or **presentation** is true.  
   - *Applicability*: When either attribute is true, ensure 'a' is on.  
   - *Unresolved*: If both are true, 'a' is still required once.

2. **Device 'b'** is required if **breakout_groups** is true.  
   - *Applicability*: Always on when breakout_groups is true.  
   - *Unresolved*: No conflicting rules.

3. **Device 'c'** is required if **presentation** is true.  
   - *Applicability*: Always on when presentation is true.  
   - *Unresolved*: No conflicting rules.

4. **Device 'd'** is required if **large_meeting** is true.  
   - *Applicability*: Always on when large_meeting is true.  
   - *Unresolved*: No conflicting rules.

5. **Device 'e'** is required if **training**, **large_meeting**, or **presentation** is true.  
   - *Applicability*: On if any of these attributes is true.  
   - *Unresolved*: Conflicts may arise if multiple attributes are true (e.g., training and large_meeting), but the rule remains consistent.

6. **Device 'f'** is required if **training** or **large_meeting** is true.  
   - *Applicability*: On if either attribute is true.  
   - *Unresolved*: No conflicting rules.

7. **Device 'x'** is required if **remote_attendees** is true.  
   - *Applicability*: Always on when remote_attendees is true.  
   - *Unresolved*: No conflicting rules.

**Unresolved Cases:**  
- **Device 'e'** and **'f'** may require additional checks if multiple attributes (e.g., training and large_meeting) are true. However, the rules already cover this by requiring 'e' and 'f' in such cases.  
- **Device 'a'** may be toggled unnecessarily if both **breakout_groups** and **presentation** are true, but the rule ensures it is only required once.  

**Evidence from Trajectories:**  
- **R01 (breakout_groups true)**: 'a' and 'b' are on.  
- **R05 (training, large_meeting, breakout_groups true)**: 'a', 'b', 'd', 'e', 'f' are on.  
- **R06 (presentation true)**: 'a' and 'c' are on.  
- **R02 (remote_attendees true)**: 'x' is on.  
- **R03 (training true)**: 'e' and 'f' are on.  

**Applicability:**  
- The rules are consistent across successful trajectories (e.g., R01, R04, R05, R09, R12, R20) and align with the policy of using up to two attributes per device.  
- Failures (e.g., R02, R03, R06) are attributed to incorrect toggling of devices not required by the rules (e.g., turning off 'x' when remote_attendees is true).  

**Skill Summary:**  
Use the above rules to determine required devices based on booking attributes. Ensure each device is set to the correct state (on/off) regardless of initial configuration. Prioritize rules for 'a', 'b', 'c', 'd', 'e', 'f', and 'x' as outlined. Resolve conflicts by applying the most specific attribute rules first.