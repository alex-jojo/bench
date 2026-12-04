---
name: multi-select-mr12-r15
description: |
  Provisional Skill: Breakout Groups Require Specific Devices On
---

### Provisional Skill: Breakout Groups Require Specific Devices On

**Observations from R15:**  
- **Booking Attributes:** `breakout_groups = true`, `large_meeting = true`  
- **Initial State:** Devices `d`, `f`, `x` were on.  
- **Actions Taken:** User turned off `d`, `f`, `x` and turned on `a`, `b`. Final state: `a`, `b` on.  
- **Outcome:** `task_success = false`  

**Supported Rule:**  
When `breakout_groups = true`, devices `d`, `f`, `x` **must remain on** (or be turned on). Turning them off in this context led to task failure, suggesting they are required for breakout group functionality.  

**Applicability:**  
This rule applies to episodes where `breakout_groups = true`, regardless of other attributes like `large_meeting`.  

**Unresolved Alternatives:**  
- **Untested Possibility:** The failure might stem from other factors (e.g., `a` and `b` being incorrect, or additional devices needing adjustment).  
- **Excluded Possibility:** The evidence rules out the hypothesis that `d`, `f`, `x` can be safely turned off when `breakout_groups = true`.  

**Caveats:**  
- A single episode cannot confirm an *always* rule. Future episodes with `breakout_groups = true` must verify if `d`, `f`, `x` remain on for success.  
- Other attributes (e.g., `large_meeting`) may interact with this rule but are not tested here.  

**Reference:**  
Trajectory R15: `breakout_groups = true` → `d`, `f`, `x` off → `task_success = false`.
