---
name: multi-select-ol03-r09
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  

**Supported Rules:**  
1. **Section `a` (Position/Start Date):** Included because the work order specifies `position` and `start_date` fields (required for all employees).  
2. **Section `b` (Contact Info):** Included because the work order provides `contact_name` and `contact_email` (required for all employees).  
3. **Section `d` (Handover Details):** Included because the work order specifies `handover_method` and `handover_date` (required for cross-city moves).  

**Evidence for Inclusion:**  
- `cross_city_move` is true → `section d` is required (handover details).  
- `company_equipment` is true → no conflict with section inclusion.  
- `support_requested` is false → `section e` (relocation) is excluded.  

**Unresolved Alternatives:**  
- **Section `e` (Relocation):** The work order has `cross_city_move` true and `relocation_deadline`, but `support_requested` is false. The policy does not explicitly rule out `section e` in this case, as relocation details might still be required even without a support request. This remains untested.  

**Alternative Explanations:**  
- The absence of `section e` could reflect a policy that excludes relocation sections when `support_requested` is false, even if `cross_city_move` is true.  
- The inclusion of `section d` might be mandatory for cross-city moves, regardless of other flags.  

**Applicability:**  
- The policy requires sections based on flags, but ambiguity exists for `section e` when `cross_city_move` and `support_requested` conflict.  

**Trajectory ID:** R09  
**Observation Cite:** Final draft includes `a`, `b`, `d`; excludes `c`, `e`.
