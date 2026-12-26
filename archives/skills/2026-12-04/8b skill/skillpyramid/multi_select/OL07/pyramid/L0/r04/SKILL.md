---
name: multi-select-ol07-r04
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules:**
1. **Always Required Sections:**  
   - **Section a** (Position, Start Date): Always included.  
   - **Section b** (Contact Name, Email): Always included.  

2. **Conditional Inclusion:**  
   - **Section e** (Relocation Contact, Deadline): Included **if** `support_requested` is true.  
   - **Section f** (Access Slot): Included **if** `normally_remote` is true.  

**Evidence from Trajectory R04:**  
- `support_requested: true` → Section e included (relocation details).  
- `normally_remote: true` → Section f included (access slot).  
- Sections a and b were always present in the final draft, regardless of attribute values.  

**Unresolved Alternatives:**  
- **Section c/d:** Not tested in this case. Their inclusion may depend on other attributes (e.g., `cross_city_move`, `company_equipment`) not evaluated here.  
- **Overlap Conditions:** The policy allows sections to depend on up to two attributes. For example, a section might require both `cross_city_move` and `company_equipment`, but this scenario does not test such combinations.  

**Excluded Possibilities:**  
- **Section e** is not included if `support_requested` is false (e.g., trajectory with `support_requested: false` would omit it).  
- **Section f** is not included if `normally_remote` is false (e.g., an employee working on-site would exclude it).  

**Note:** This skill is provisional and applies only to the observed conditions in R04. Other scenarios may require additional rules.
