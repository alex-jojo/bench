---
name: multi-select-mr10-r05
description: |
  Skill: Device Configuration Based on Meeting Attributes with Shared Reuse
---

### Skill: Device Configuration Based on Meeting Attributes with Shared Reuse

**Supported Rules:**  
1. **Remote Attendees + Large Meeting → Device D On**  
   - Observed in trajectory R05: When `remote_attendees` and `large_meeting` are true, device **d** was explicitly turned on (step 2). This aligns with the need for additional connectivity in large, remote-heavy meetings.  
   - **Cite:** Step 2 (`set_device("d", true)`) earned a reward, confirming this rule.  

2. **Breakout Groups + Large Meeting → Device F On**  
   - Observed in trajectory R05: When `breakout_groups` and `large_meeting` are true, device **f** was turned on (step 3). This likely supports infrastructure for splitting into smaller groups.  
   - **Cite:** Step 3 (`set_device("f", true)`) earned a reward, confirming this rule.  

**Shared Reuse for Training & Breakout Groups**  
- **[reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups are true | provides: ensures 'a' and 'b' are on, 'y' is off]**  

**Workflow**  
1. If `remote_attendees` and `large_meeting` are true, turn on device **d**  
2. If `breakout_groups` and `large_meeting` are true:  
   - Turn on device **f**  
   - [reuse skill: activate-a-b-deactivate-y | when: training and breakout_groups are true | provides: ensures 'a' and 'b' are on, 'y' is off]  
3. If `training` and `breakout_groups` are true, ensure device **y** is off  

**Verification**  
- Confirm `d` is on when `remote_attendees` and `large_meeting` are true  
- Confirm `f` is on when `breakout_groups` and `large_meeting` are true  
- Confirm `a` and `b` are on, and `y` is off when `training` and `breakout_groups` are true  

**Constraints / Guardrails**  
- Only applies when `remote_attendees`/`large_meeting` or `breakout_groups`/`large_meeting` conditions are met  
- Reuse of `activate-a-b-deactivate-y` is restricted to `training` and `breakout_groups` being true  
- Preserves existing rules for other attribute combinations  

**Output**  
- Devices **d** and **f** are on for large meetings with remote attendees or breakout groups  
- Devices **a** and **b** are on, and **y** is off for training sessions with breakout groups
