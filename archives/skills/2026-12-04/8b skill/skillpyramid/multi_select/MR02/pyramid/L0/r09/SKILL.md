---
name: multi-select-mr02-r09
description: |
  Skill: Large Meeting Setup
---

### Skill: Large Meeting Setup  
**Rules:**  
- When `large_meeting` is **true**, ensure devices **a, b, c, e** are **on**.  
- Devices **d** and **x** are **off**.  

**Applicability:**  
This rule applies to the booking attributes observed in trajectory **R09** (`large_meeting`: true, `presentation`: true, `remote_attendees`: false, `training`: false, `breakout_groups`: false). The steps taken in this episode align with turning on **a, b, c, e** and turning off **d** and **x**, confirming the target state.  

**Evidence:**  
- **Step 1–5:** Devices **a**, **c**, **e** were turned on (initially off), while **d** and **x** were turned off (initially on).  
- **Final state:** `["a", "b", "c", "e"]` matches the required configuration.  
- **Task success:** The final `ready()` call confirmed the correct state.  

**Unresolved Alternatives:**  
- **Other attributes** (e.g., `presentation`, `training`) may influence device states, but this episode does not provide evidence to confirm or refute their role.  
- **Device catalog ambiguity:** Without explicit device roles (e.g., "a" = projector, "x" = whiteboard), alternative interpretations of device functions remain possible.  

**Excluded Possibilities:**  
- The evidence rules out the need to keep **d** or **x** on for this booking configuration.  
- No single attribute (e.g., `presentation`: true) alone explains the full device setup; the combination of `large_meeting`: true and other attributes likely drives the decision.  

**Limitation:**  
This rule is derived from a single episode and does not generalize to all cases. For example, a `large_meeting` with `breakout_groups`: true might require different configurations.
