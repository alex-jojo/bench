---
name: multi-select-ol12-r16
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules:**  
1. **Cross-City Move (true)**: Requires **section `e`** (relocation contact and deadline) and **section `f`** (access slot).  
   - Evidence: `cross_city_move` is true, and sections `e` and `f` are included in the final draft.  
2. **Support Requested (true)**: Requires **section `e`** (relocation contact and deadline).  
   - Evidence: `support_requested` is true, and section `e` is included.  
3. **Always Required Sections**:  
   - **Section `a`** (position and start date) and **section `b`** (contact name and email) are always included, regardless of attributes.  
   - Evidence: These sections are present in the final draft even when `cross_city_move` is true.  

**Rules Excluded by Evidence:**  
- **Section `d`** (company equipment) is not included because `company_equipment` is false.  
- **Section `c`** (unrelated fields) is not required, as no evidence links it to the attributes.  

**Unresolved Alternatives:**  
- **Normally Remote (true)**: No evidence directly links this attribute to section inclusion. The access slot (`f`) is included, but its necessity for remote employees is untested.  
- **Company Equipment (false)**: Excluded, but the policy allows for sections to be optional. Future cases with `company_equipment` true may require section `d`.  

**Key Observations:**  
- The final draft includes only sections `a`, `b`, `e`, and `f`, aligning with the attributes.  
- The inclusion of `e` and `f` is tied to `cross_city_move` and `support_requested`, while `a` and `b` are always required.  
- No evidence confirms or denies the role of `normally_remote` in section selection.  

**Trajectory ID:** R16  
**Final Draft Sections:** `a`, `b`, `e`, `f` (all fields correct).
