---
name: multi-select-ol01-r16
description: |
  Provisional Skill: Section Inclusion Rules Based on Attributes
---

### Provisional Skill: Section Inclusion Rules Based on Attributes

**Observed Rules from Trajectory R16:**
1. **Section `c` (Company Equipment)** is required when `company_equipment` is **true**.  
   - Evidence: The work order has `company_equipment: true`, but the draft omitted section `c`, contributing to task failure.  
2. **Section `e` (Relocation Support)** is required when `support_requested` is **true**.  
   - Evidence: The work order has `support_requested: true`, but the draft omitted section `e`, contributing to task failure.  
3. **Section `f` (Access Slot)** must use the exact `access_slot` value from the reference.  
   - Evidence: The draft used an incorrect date (`2028-07-17`) instead of the reference value (`2027-08-09`), invalidating the section.  

**Untested Possibilities:**  
- Whether sections `a`, `b`, or `d` are conditionally required (e.g., based on `normally_remote` or `cross_city_move`).  
- Whether `section f` is required only when `normally_remote` is **false** (contradicted by this case, where `normally_remote: true` and `f` was attempted).  

**Excluded Possibilities:**  
- Sections `c` and `e` are not required when their corresponding flags are **false** (not applicable here).  
- Section `f` can be omitted if `normally_remote` is **true** (contradicted by the attempt to write `f` in this case).  

**Unresolved Alternatives:**  
- The policy may require sections `c` and `e` regardless of flags, but the failure here suggests they are conditionally required.  
- The error in `section f` may have been a data entry mistake rather than a policy misunderstanding.  

**Actionable Rule:**  
Include **section `c`** if `company_equipment: true`, **section `e`** if `support_requested: true`, and verify **section `f`** against the reference `access_slot` value.
