---
name: multi-select-mr07-r02
description: |
  Skill: Device Setup for Training and Large Meetings with Breakout Groups
---

### Skill: Device Setup for Training and Large Meetings with Breakout Groups  
**Rules:**  
- **Required devices when `training` is true:** Devices `e` and `f` must be on.  
- **Required devices when `large_meeting` is true:** Devices `b`, `d`, and `f` must be on.  
- **Remote attendees (`remote_attendees` true) and breakout groups (`breakout_groups` true) imply additional devices (`e`, `f`) are needed.**  
- **Devices `a` and `x` are not required under these conditions.**  

**Applicability:**  
- The booking attributes (`training` and `large_meeting` both true) necessitate `e` and `f` being on.  
- `b` and `d` remained on from the initial state, aligning with `large_meeting` requirements.  
- `a` and `x` were turned off, which aligns with the policy of not requiring them for this setup.  

**Unresolved Alternatives:**  
- The task failed despite correct adjustments to `e`, `f`, and `b`, `d`. This suggests a possible oversight in the policy (e.g., a missing device requirement) or an untested interaction (e.g., `breakout_groups` requiring additional devices).  
- The final state (`b`, `d`, `e`, `f` on) matches the observed rewards but does not meet the hidden target state, indicating ambiguity in the policy's device rules.  

**Evidence:**  
- Step 2 and 3 (turning `e` and `f` on) earned rewards, confirming their necessity.  
- Step 4 (turning `x` off) earned a reward, implying it was initially incorrect.  
- The final `ready()` call failed, suggesting an unmet requirement (e.g., a device left off or on).  

**Caveat:**  
This skill applies to the given booking attributes but does not rule out other configurations. The failure highlights unresolved cases where additional devices or interactions may be required.  

[reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups: true | provides: ensures a and b are on]

**Workflow**  
1. Check if `training` is true. If so, ensure devices `e` and `f` are explicitly turned **on**.  
2. Check if `large_meeting` is true. If so, ensure devices `b`, `d`, and `f` are on.  
3. If `breakout_groups` is true, activate devices `a` and `b` (handled by reused skill).  
4. Ensure devices `a` and `x` are turned **off** unless explicitly required by other rules.  
5. Call `ready()` when all required devices match the target state.  

**Verification**  
- Confirm devices `e`, `f`, `b`, and `d` are in the `on` state after execution.  
- Verify devices `a` and `x` are in the `off` state unless overridden by other rules.  
- Ensure the reused skill's conditions (`breakout_groups: true`) are met for device activation.  

**Constraints / Guardrails**  
- This rule is **narrower** than broader skills (e.g., r01, r03, r04) and does not override their additional requirements.  
- Does not handle device states for other attributes like `training` or `large_meeting`.  
- Relies on the `enable-devices-a-b-breakout-groups` skill to manage `a` and `b` states when `breakout_groups` is true.
