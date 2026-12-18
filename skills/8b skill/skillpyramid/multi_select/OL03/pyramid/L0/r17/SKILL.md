---
name: multi-select-ol03-r17
description: |
  **Skill: Provisional Rule for Onboarding Sections with Appointment Requirement**
---

**Skill: Provisional Rule for Onboarding Sections with Appointment Requirement**  
**Supported Rules:**  
1. **Appointment (a):** Always required as a mandatory section.  
   - *Evidence:* Consistently required across all onboarding processes per shared atomic capability.  
   - *Reuse:* [reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]  

2. **Relocation Support (e):** Required if `cross_city_move` is true, regardless of `support_requested`.  
   - *Evidence:* The employee is moving from another city (`cross_city_move = true`), and `e` was added despite `support_requested = false`. This suggests a policy prioritizing relocation logistics over the employee’s request.  
   - *Unresolved:* Could `support_requested` override this rule in other cases? The evidence does not confirm or deny this.  

3. **Anniversary Benefit (y):** Required if `normally_remote` is true.  
   - *Evidence:* The employee works remotely (`normally_remote = true`), and `y` was included. This aligns with a possible policy linking remote work to anniversary benefits.  
   - *Unresolved:* Could other factors (e.g., tenure, role) influence this? The evidence does not address alternative explanations.  

**Excluded Possibility:**  
- `e` is not required if `support_requested = false`. The inclusion of `e` in this case contradicts this, as the employee did not request support.  

**Untested Possibility:**  
- `y` might depend on additional criteria (e.g., employment duration). The current evidence only ties it to `normally_remote`.  

**Citation:**  
- Trajectory R17: Added `e` and `y` under `cross_city_move = true` and `normally_remote = true`, respectively.  
- Policy: Rules for `e` and `y` are inferred from the observed inclusion, but not explicitly defined in the reference material.  

**Note:** This skill applies to the specific conditions in the trajectory. Generalization requires further validation.
