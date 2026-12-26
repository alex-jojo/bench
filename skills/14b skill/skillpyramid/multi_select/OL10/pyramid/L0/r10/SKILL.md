---
name: multi-select-ol10-r10
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Evidence:**

1. **Relocation Support (Section `e`)** is required when `cross_city_move` is true **and** `support_requested` is true.  
   - Observed in trajectory `R10`: The employee moved from another city (`cross_city_move = true`) and requested relocation support (`support_requested = true`).  
   - **Excluded**: Sections `x` (Referral award) and `y` (Anniversary benefit) were added but are unrelated to relocation.  
   - **Unresolved**: No evidence links `x` or `y` to the given facts.  

2. **Equipment Handover (Section `d`)** is required when `company_equipment` is true.  
   - Observed in trajectory `R10`: The company issues equipment (`company_equipment = true`).  
   - **Excluded**: The draft omitted `d`, contributing to task failure.  

3. **Standard Onboarding Sections (`a`, `b`, `c`)** are always required for new hires.  
   - Observed in trajectory `R10`: Sections `a` (Appointment), `b` (Onboarding contact), and `c` (Training schedule) were added but not confirmed as mandatory by policy.  
   - **Unresolved**: Policy does not explicitly require these sections; their inclusion may be habitual.  

**Untested Possibilities:**  
- Whether `f` (Remote access) is required when `normally_remote` is true.  
- Whether `x` or `y` ever apply to relocation or equipment cases.  

**Task Failure Cause:**  
The draft lacked `d` (Equipment handover) and `e` (Relocation support), which were required by the facts. Unrelated sections `x` and `y` were added instead.  

**Future Actions:**  
Always include `e` when `cross_city_move` and `support_requested` are true, and include `d` when `company_equipment` is true. Avoid adding `x` or `y` unless explicitly required by policy.
