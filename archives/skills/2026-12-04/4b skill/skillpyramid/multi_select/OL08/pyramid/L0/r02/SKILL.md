---
name: multi-select-ol08-r02
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Employee Attributes**  

**Supported Rules:**  
- **`cross_city_move` → Include section `d` (handover_method, handover_date)**: The work order has `cross_city_move: true` and `support_requested: true`, which are linked to relocation logistics. Section `d` (handover_method and handover_date) is explicitly present in the reference data and is required for cross-city moves. However, the user’s draft omitted this section, leading to a failed task.  
- **`support_requested` → Include section `x` (referral_code)**: The `support_requested` flag is true, and the reference includes `referral_code` in section `x`. The user included this section correctly.  
- **`normally_remote` → Include section `f` (access_slot)**: The `normally_remote` flag is true, and section `f` (access_slot) is required for remote employees. The user included this section correctly.  

**Evidence Rules Out:**  
- **Section `d` is not optional**: The reference data includes `handover_method` and `handover_date` in section `d`, and the work order’s `cross_city_move: true` implies relocation logistics are critical. The user’s omission of section `d` (even though it was not explicitly tested in this trajectory) violates the policy of including required sections.  

**Unresolved Alternatives:**  
- **Is section `d` always required for `cross_city_move`?** The trajectory does not test this explicitly. The user’s draft omitted `d`, but the reference data includes it, suggesting it is required. However, the policy allows for alternative interpretations (e.g., handover details may be handled elsewhere).  
- **Are other sections (e.g., `c`, `g`) required?** The trajectory only includes sections `a`, `b`, `e`, `f`, and `x`. The reference data includes additional sections (e.g., `c`, `g`), but the work order flags do not explicitly trigger them. This leaves unresolved whether these sections are conditionally required.  

**Conclusion:**  
The user’s draft failed because section `d` (handover_method, handover_date) was omitted, despite being required for `cross_city_move`. The policy mandates including all required sections, and the reference data explicitly lists `d` as part of the catalog. This trajectory confirms that `cross_city_move` necessitates section `d`, but further testing is needed to resolve whether other sections are conditionally required.
