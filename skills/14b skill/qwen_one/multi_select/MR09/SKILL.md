

### Reusable Skill for Room Setup

**Rule Summary**  
Devices **a** and **b** are **always required** when the room is ready. Additional devices are toggled based on the booking attributes as follows:

- **c** is **on** if **presentation** is true.
- **d** is **on** if **training**, **remote_attendees**, **large_meeting**, or **breakout_groups** is true.
- **e** is **on** if **training** is true.
- **f** is **on** if **remote_attendees** is true.

All other devices not explicitly required should be **off**.

---

### Evidence and Applicability

- **Core Requirement (a and b):**  
  In all successful cases (R01, R04, R05, R08, R09, R12, R13, R16, R17, R20), devices **a** and **b** were **on** in the final state. This holds even when other attributes (e.g., `breakout_groups`, `training`) are false (e.g., R01, R19).  
  **Citations:** R01, R04, R05, R08, R09, R12, R13, R16, R17, R20.

- **c (presentation):**  
  When `presentation` is true, **c** is **on** in successful cases (R03, R09, R12, R13, R20). When `presentation` is false, **c** is **off** (e.g., R01, R04, R05, R08).  
  **Citations:** R03, R09, R12, R13, R20.

- **d (training, remote_attendees, large_meeting, breakout_groups):**  
  **d** is **on** in successful cases when any of these attributes are true (e.g., R04, R05, R08, R12, R13, R16, R17, R20). When none apply (e.g., R01), **d** is **off**.  
  **Citations:** R01, R04, R05, R08, R12, R13, R16, R17, R20.

- **e (training):**  
  **e** is **on** when `training` is true (R03, R04, R12, R16). When `training` is false, **e** is **off** (e.g., R01, R05).  
  **Citations:** R03, R04, R12, R16.

- **f (remote_attendees):**  
  **f** is **on** when `remote_attendees` is true (R05, R08, R16, R20). When `remote_attendees` is false, **f** is **off** (e.g., R01, R04).  
  **Citations:** R05, R08, R16, R20.

---

### Unresolved Cases

- **R09:**  
  `large_meeting` is true, but **d** is **off** in the final state. This contradicts the rule that **d** is on when `large_meeting` is true.  
  **Possible Explanation:** `large_meeting` might not require **d** if other attributes (e.g., `breakout_groups`) are false.

- **R19:**  
  `remote_attendees` is true, but **f** is **off** in the final state. This contradicts the rule that **f** is on when `remote_attendees` is true.  
  **Possible Explanation:** `remote_attendees` might not require **f** if `presentation` is false or other attributes override.

---

### Final Skill

> **Always turn on devices `a` and `b`. If `presentation` is true, also turn on `c`. If `training`, `remote_attendees`, `large_meeting`, or `breakout_groups` is true, also turn on `d`. If `training` is true, also turn on `e`. If `remote_attendees` is true, also turn on `f`. All other devices should be off.**  

This rule aligns with the majority of successful cases but leaves a few edge cases unresolved.