---
name: multi-select-ol01-r08
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Rules**
---

**Provisional Skill: Onboarding Letter Section Inclusion Rules**  
Based on the trajectory, the following rules are supported:  

1. **Section `a` (Position/Start Date)** is always required.  
   - **Evidence**: The final draft includes section `a` with correct fields (`position`: "Design Assistant", `start_date`: "2027-06-14"). The task success confirms this section is mandatory regardless of attributes.  

2. **Section `b` (Contact Info)** is required when `support_requested` is true.  
   - **Evidence**: The work order has `support_requested: true`, and section `b` (contact_name: "Robin Hale", contact_email: "robin.hale@example.org") is included. This aligns with the policy’s requirement to include contact details for relocation support.  

3. **Section `f` (Access Slot)** is required when `normally_remote` is true.  
   - **Evidence**: The work order has `normally_remote: true`, and section `f` includes the access slot ("2027-06-14 11:00 UTC"). This matches the policy’s rule for remote employees.  

**Unresolved Alternatives**:  
- **Relocation Section (e.g., `e`)**: The work order has `support_requested: true`, but the final draft excludes a potential relocation section (e.g., `e` with fields like `relocation_contact` or `relocation_deadline`). This may be due to `cross_city_move: false`, which rules out relocation needs. However, the policy allows sections to be omitted if attributes do not apply, so this remains untested.  

**Policy Implications**:  
- **Excluded**: Sections like `e` (relocation) are not required when `cross_city_move` is false, even if `support_requested` is true.  
- **Included**: Sections `a`, `b`, and `f` are required based on `normally_remote` and `support_requested`.  

**Citation**: Trajectory `R08` (steps 1–3, final draft). The successful submission confirms that sections `a`, `b`, and `f` are correctly included, while others are omitted per attribute rules.
