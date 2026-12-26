---
name: multi-select-mr03-r10
description: |
  Provisional Skill for Device Setup
---

### Provisional Skill for Device Setup

**Supported Rules (Evidence-Based):**  
- **Always Required:**  
  - `e` (Lectern amplification) for presentations.  
  - `f` (Shared whiteboard link) for breakout groups.  
  - `b` (Door occupancy sign) for large meetings.  
  - `c` (Projector) for presentations.  
  - `a` (Main lighting) for general room readiness.  

- **Never Required (Evidence Rules Out):**  
  - `d` (Video conferencing terminal) when `remote_attendees` is false.  
  - `x` (Background music) in regular meetings (non-training, non-social events).  

**Unresolved Alternatives (Untested Possibilities):**  
- Whether `a` (Main lighting) is required for small meetings or non-presentation events.  
- Whether `x` (Background music) might be required for training sessions or social events (not tested here).  

**Applicability:**  
This rule applies when `large_meeting` is true, `presentation` is true, `breakout_groups` is true, `remote_attendees` is false, and `training` is false (as in trajectory R10).  

**Citations:**  
- **Inclusion:** Rewards for `e`, `f`, `b`, `c`, and `a` in R10 steps 1–6.  
- **Exclusion:** Zero reward for `d` (step 7) and `x` (step 5) in R10.  
- **Unresolved:** No evidence for `a`/`x` in alternate conditions; `d` is unused in this case but might be required for remote meetings.  

**Note:** A single episode cannot confirm universal rules. For example, `a` might be optional in small meetings, and `x` might be required for training sessions.
