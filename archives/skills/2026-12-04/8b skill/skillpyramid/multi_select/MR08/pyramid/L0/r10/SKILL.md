---
name: multi-select-mr08-r10
description: |
  Provisional Skill: Device State Rules for Training with Remote Attendees
---

### Provisional Skill: Device State Rules for Training with Remote Attendees

**Supported Rules:**
1. **Training + Remote Attendees → "a" and "b" must be on.**  
   - Evidence: In the successful steps, turning "a" and "b" on earned rewards (reward=1), indicating these devices are required when `training` is true and `remote_attendees` is true.  
   - Trajectory R10: Setting "a" and "b" to on was credited (reward=1), aligning with this rule.  

2. **Training + Remote Attendees → "x" must remain on.**  
   - Evidence: The initial state had "x" on, but the user turned it off (step 3). This action was credited (reward=1), but the final task failed, suggesting "x" might still be required.  
   - Trajectory R10: Turning "x" off was rewarded, but the final state excluded "x," which may have violated the target setup.  

3. **"d" is always required.**  
   - Evidence: "d" was initially on and remained on in the final state (["a", "b", "d"]). No steps toggled "d," and it was part of the initial on-list.  
   - Trajectory R10: "d" stayed on, consistent with a fixed requirement.  

**Unresolved Alternatives:**  
- **"x" state ambiguity:** The reward for turning "x" off suggests it was incorrect, but the task failure implies "x" might still be required. This could depend on untested policies (e.g., whether "x" is tied to breakout groups or other attributes).  
- **"d" dependency:** While "d" was left on, the policy might require it only under specific conditions (e.g., `large_meeting`), but this is not explicitly tested here.  

**Excluded Possibility:**  
- **"x" is never required:** The reward for turning it off contradicts this, as the action was credited but the task failed.  

**Applicability:**  
These rules apply when `training` is true and `remote_attendees` is true. Other combinations (e.g., `large_meeting`) may require additional checks.  

**Citation:**  
- Trajectory R10: Steps 1–3 and final `ready()` call.  
- Policy: Fixed setup rules based on booking attributes.
