---
name: multi-select-ol03-r16
description: |
  Provisional Skill: Onboarding Section Selection Rules
---

### Provisional Skill: Onboarding Section Selection Rules

**Supported Rules:**  
1. **Appointment (a)** is required for all onboarding processes.  
   - *Evidence:* Added first, rewarded, and confirmed by the successful outcome.  

2. **Training Schedule (c)** is required if the employee is normally remote (`normally_remote = true`).  
   - *Evidence:* Added second, rewarded, and aligns with the employee's remote work status.  

3. **Relocation Support (e)** is **not required** when `cross_city_move = false` and `support_requested = false`.  
   - *Evidence:* The employee is staying in the same city and did not request support, yet the assistant added `e`. This is an **untested possibility** not ruled out by the evidence.  

4. **Equipment Handover (d)** is required if `company_equipment = true`.  
   - *Evidence:* The assistant omitted `d` despite `company_equipment = true`, suggesting a potential policy gap or untested exclusion.  

**Unresolved Cases:**  
- **Section `e` (Relocation Support):** Added despite no relocation needs, indicating ambiguity in the policy.  
- **Section `d` (Equipment Handover):** Omitted despite `company_equipment = true`, possibly due to untested policy exceptions or errors.  

**Trajectory IDs & Observations:**  
- **Step 1 (a):** Reward 1 → Confirmed necessity.  
- **Step 2 (c):** Reward 1 → Confirmed necessity for remote roles.  
- **Step 3 (e):** Reward 1 → Unresolved inclusion despite no relocation needs.  
- **Step 4 (x):** Reward 1 → Untested inclusion of `x` (Referral Award) with no explicit policy linkage.  

**Conclusion:**  
The trajectory demonstrates that `a` and `c` are reliably required, while `e` and `x` are untested possibilities. `d` is likely required but omitted, highlighting potential policy inconsistencies. Future tasks should prioritize `a` and `c` and re-evaluate `e` and `d` based on explicit policy rules.

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
