---
name: multi-select-ol11-r05
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Cross-City Move (true)**: The `relocation_contact` and `relocation_deadline` fields (section **e**) are required.  
2. **Cohort Training (true)**: The `training_session` and `training_date` fields (section **d**) are **not** included in the final draft, suggesting this attribute does not mandate section **d** in this instance.  
3. **Access Slot (true)**: The `access_slot` field (section **f**) is included, indicating it is required when the employee’s `normally_remote` status is false.  
4. **Position and Contact Info (always required)**: Sections **a** (position) and **b** (contact details) are always included regardless of attributes.  

**Evidence Rules Out:**  
- Section **d** (training-related) is **not required** in this case, despite `cohort_training` being true. The final draft excludes it, and the task succeeds with the included sections.  

**Untested Possibility:**  
- Whether `cohort_training` (true) necessitates section **d** (training details) remains unresolved. The current evidence does not confirm this, as the letter is valid without it.  

**Unresolved Alternatives:**  
- If `support_requested` were true, would section **g** (relocation support) be required? The current trajectory does not test this.  
- The `benefit_name` (book voucher) in the reference is not included in the final draft, but its necessity depends on unverified policy rules.  

**Applicability:**  
- Sections **a**, **b**, **e**, and **f** are required based on the observed attributes. Section **d** is excluded, but this does not rule out its general requirement.  

**Trajectory ID:** R05  
**Observations:** Steps 1–4 successfully added sections **a**, **b**, **e**, and **f**; submission confirmed correctness.
