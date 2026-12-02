---
name: multi-select-ol09-r10
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
1. **Cross-City Move (true)** → **Section e (Relocation Info)** is required. The final draft includes `relocation_contact` and `relocation_deadline`, aligning with the move's necessity.  
2. **Support Requested (false)** → **Section c (Equipment)** is **not** required. The final draft excludes section c, even though `company_equipment` is true, suggesting that relocation-related sections (e) take precedence over equipment details.  

**Evidence-Ruled-Out Possibility:**  
- **Company Equipment (true)** does **not** mandate **Section c**. The final draft omits section c, and no evidence in the trajectory confirms its inclusion.  

**Unresolved Alternative:**  
- **Company Equipment (true)** might require **Section c**, but the trajectory’s success (task_success: true) relies on excluding section c. This could reflect a policy prioritizing relocation details over equipment for cross-city moves, or the reference sheet’s values for section c are irrelevant here.  

**Applicability:**  
- **Section e** is always required for `cross_city_move: true`, regardless of other attributes.  
- **Section c** is **not** required when `support_requested: false`, even if `company_equipment: true`.  

**Trajectory Cite:**  
- Episode R10 (final draft includes a, b, d, e; excludes c).  
- Observation: `submit` succeeds with correct sections, confirming that section e is required and section c is optional.
