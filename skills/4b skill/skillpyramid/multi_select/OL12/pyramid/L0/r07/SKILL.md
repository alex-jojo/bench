---
name: multi-select-ol12-r07
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  

**Supported Rules:**  
1. **`support_requested` = true → Include section `e` (relocation_contact, relocation_deadline)**  
   - The work order has `support_requested: true`, and section `e` is included in the final draft. This aligns with the policy of including sections based on attributes.  

2. **`company_equipment` = true → Include section `d` (handover_method, handover_date)**  
   - The work order has `company_equipment: true`, and section `d` is included. This matches the observed inclusion of handover details.  

3. **Always Required Sections `a` and `b`**  
   - Sections `a` (position, start_date) and `b` (contact_name, contact_email) are included in all cases, as evidenced by their presence in the final draft regardless of other flags.  

**Evidence Rules Out:**  
- **`cross_city_move` = false does not exclude section `e`**  
   - The work order has `cross_city_move: false`, but section `e` is still included. This rules out the hypothesis that cross-city moves are a prerequisite for including relocation-related sections.  

**Unresolved Alternative:**  
- **Could `support_requested` = true require section `e` even without `cross_city_move` = true?**  
   - The current evidence confirms that `support_requested` is sufficient to include section `e`, but the policy does not explicitly state whether `cross_city_move` is a secondary condition. This remains untested.  

**Trajectory ID:** R07  
**Observations:**  
- Sections `a`, `b`, `d`, and `e` are included in the final draft, with all fields correct.  
- The submission is successful, confirming the inclusion of these sections under the given flags.  

**Conclusion:**  
The policy correctly includes sections based on `support_requested` and `company_equipment`, while always required sections `a` and `b` are consistently added. The role of `cross_city_move` in section `e` remains unresolved.
