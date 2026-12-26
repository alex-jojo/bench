---
name: multi-select-mr08-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When `remote_attendees` is true, the device `x` must be on. This is supported by the trajectory where turning `x` off (step 3) led to a failed task (`task_success`: false), while the initial state included `x` on. The evidence rules out `x` being off in this scenario.  

**Rules Established:**  
1. **remote_attendees → x is on**: The trajectory confirms that turning `x` off when `remote_attendees` is true results in failure, implying `x` must be on.  
2. **training → devices a and b are on**: The steps turned on `a` and `b` (rewarded) in a training session (`training`: true), suggesting these devices are required for training.  

**Unresolved Alternatives:**  
- **Large meeting requirements**: The booking has `large_meeting`: false, but no evidence directly links this to device states.  
- **Breakout groups**: `breakout_groups`: false, but the trajectory does not test device states for group dynamics.  

**Evidence Cited:**  
- Trajectory ID: `R10`  
- Step 3: `set_device(x, false)` caused task failure, confirming `x` must be on when `remote_attendees` is true.  
- Initial on-list: `["d", "x"]` (with `x` on), but steps turned it off, leading to failure.
