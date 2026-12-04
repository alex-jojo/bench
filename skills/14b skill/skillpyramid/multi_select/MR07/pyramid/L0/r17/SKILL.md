---
name: multi-select-mr07-r17
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rules:**
- When `presentation` is **true**, `remote_attendees` is **true**, and `large_meeting` is **true**, devices **a, b, c, d, e** should be **on**.  
  *Evidence:* Trajectory **R17** successfully turned on all devices (a–e) under these conditions and achieved `task_success: true`.

**Applicability:**
- This rule applies to scenarios with a presentation, remote participants, and a large group. It does not address `training` or `breakout_groups` (both **false** in this case).

**Unresolved Alternatives:**
- **Untested possibilities:** Whether subsets of these devices (e.g., only a, b, d) suffice if `large_meeting` is **false** or if `remote_attendees` is **false**.  
- **Excluded possibilities:** The evidence rules out leaving devices **a, b, d** off when `presentation` and `remote_attendees` are **true** (as seen in R17’s initial state, where these were off and later corrected).  

**Caveats:**
- A single example cannot establish universal rules. Other attributes (e.g., `training`) or configurations may alter device requirements.
