---
name: multi-select-ol03-r12
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules**:  
1. **Always Required Sections**:  
   - **Section `a`** (Position and Start Date): Always included regardless of flags.  
     - **Evidence**: The final draft includes section `a` with correct values (`position`: "Design Assistant", `start_date`: "2027-06-14").  
   - **Section `b`** (Contact Name and Email): Always included regardless of flags.  
     - **Evidence**: The final draft includes section `b` with correct values (`contact_name`: "Robin Hale", `contact_email`: "robin.hale@example.org").  

2. **Conditional Inclusion**:  
   - **Section `e`** (Relocation Contact and Deadline): Included if `support_requested` is true.  
     - **Evidence**: The work order has `support_requested`: `true`, and section `e` is included with correct values (`relocation_contact`: "Pat North", `relocation_deadline`: "2027-06-21").  
   - **Section `f`** (Access Slot): Included if `normally_remote` is true.  
     - **Evidence**: The work order has `normally_remote`: `true`, and section `f` is included with correct values (`access_slot`: "2027-06-14 11:00 UTC").  

**Unresolved Alternatives**:  
- **Section `e`** might also depend on `cross_city_move` being true, but the work order has `cross_city_move`: `false` and `support_requested`: `true`. This creates an untested possibility: **could `support_requested` alone justify section `e` even without a cross-city move?**  
- **Section `f`** might require additional flags (e.g., `company_equipment`), but the work order has `company_equipment`: `false` and `normally_remote`: `true`. This leaves open the question: **is `normally_remote` the sole trigger for section `f`?**  

**Policy Applicability**:  
- The fixed policy includes sections based on attributes, but the example shows that `support_requested` and `normally_remote` override other flags.  
- Sections `c`, `d`, `g`, and `h` are not included in the final draft, suggesting they are **never required** in this context.  

**Conclusion**: The draft adheres to the policy by including sections `a`, `b`, `e`, and `f` based on the flags. However, the inclusion of `e` and `f` under specific conditions (e.g., `support_requested` and `normally_remote`) remains a tested rule, while other possibilities (e.g., cross-city moves or equipment) are not confirmed.
