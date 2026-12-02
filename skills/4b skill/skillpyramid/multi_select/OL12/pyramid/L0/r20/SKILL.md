---
name: multi-select-ol12-r20
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  

**Supported Rules:**  
1. **When `cross_city_move` is true**, include **section `d`** (handover details) because the employee is moving between cities.  
2. **When `normally_remote` is false**, include **section `a`** (position and start date) as the employee works on-site.  
3. **When `support_requested` is false**, **section `e`** (relocation details) is **not required** despite the presence of relocation-related fields in the reference data.  

**Evidence for Inclusion/Exclusion:**  
- **Section `d`** is included in the final draft and correctly contains `handover_method` and `handover_date`, aligning with the `cross_city_move` flag.  
- **Section `a`** is included and correct, reflecting the employee’s on-site role (`normally_remote` is false).  
- **Section `e`** is absent in the draft, despite the reference data containing `relocation_contact` and `relocation_deadline`. The task_success is true, implying that the draft is valid, so **section `e` is not required** in this case.  

**Untested Possibility:**  
- **Section `e`** might still be required if `support_requested` is false but `cross_city_move` is true. The current evidence does not confirm this, as the draft excludes it.  

**Alternative Explanations:**  
- The absence of section `e` could be due to the employee’s relocation being handled via courier delivery (`handover_method`), which may not require a separate relocation section.  
- The reference data’s `relocation_deadline` might not apply if the employee’s move is not tied to a formal relocation process.  

**Trajectory Cited:**  
- **Episode R20**: Final draft includes sections `a`, `b`, and `d`, with `task_success` set to true.
