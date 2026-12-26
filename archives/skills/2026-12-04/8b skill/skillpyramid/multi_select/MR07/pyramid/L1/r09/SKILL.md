---
name: multi-select-mr07-r09
description: |
  Skill: Device Configuration for Large Meetings with Presentation
---

### Skill: Device Configuration for Large Meetings with Presentation  
**Rules:**  
- **Required devices:** Turn on **a**, **b**, **c**, and **e** when `large_meeting` is true and `presentation` is true, and `remote_attendees` is false.  
- **Disabled devices:** Turn off **d** and **x** under these conditions.  
- **Applicability:** This rule applies only when `large_meeting` and `presentation` are true, and `remote_attendees` is false.  

**Evidence:**  
- In **R09**, the booking attributes (`large_meeting`: true, `presentation`: true, `remote_attendees`: false) matched the conditions. The final on-list included **a**, **b**, **c**, and **e**, while **d** and **x** were turned off.  
- The steps show that **d** and **x** were explicitly disabled, aligning with the rule.  

**Unresolved Alternatives:**  
- **Other attribute combinations** (e.g., `training`: true) might require different device states, but this example does not address them.  
- **Device function mapping** (e.g., what **a** represents) is not explicitly defined, leaving ambiguity about why these specific devices are targeted.  

**Excluded Possibility:**  
- The evidence rules out the need for **d** and **x** in this scenario, as they were turned off despite starting as on.  

**Limitation:**  
- This rule is derived from a single example and cannot generalize to all cases (e.g., meetings with remote attendees or training sessions).

**Workflow:**  
1. [reuse skill: enable-devices-a-b-breakout-groups | when: breakout_groups is true | provides: ensures devices a and b are on]  
2. Check if `large_meeting` is true, `presentation` is true, and `remote_attendees` is false.  
3. If conditions are met:  
   - Turn on **a**, **b**, **c**, and **e**.  
   - Turn off **d** and **x**.  
4. Leave other devices unchanged unless specified by other rules.  

**Verification:**  
- Confirm devices **a**, **b**, **c**, and **e** are on, and **d** and **x** are off after execution.  
- Ensure no unintended changes to other devices.  

**Constraints / Guardrails:**  
- This skill does not override the broader `enable-devices-a-b-breakout-groups` rule when `breakout_groups` is true.  
- Does not handle device states for other attributes like `training` or `large_meeting` outside its defined conditions.  

**Output:**  
- Devices **a**, **b**, **c**, and **e** are on, **d** and **x** are off, and **a**/**b** are explicitly enabled via the shared rule when `breakout_groups` is true.
