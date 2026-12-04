---
name: multi-select-ol05-r11
description: |
  Provisional Skill: Section Inclusion Based on Work Order Attributes
---

### Provisional Skill: Section Inclusion Based on Work Order Attributes

**Observed Inclusions (R11):**  
- **Sections a, b, d, f** were included in the successful draft. These correspond to:  
  - **a**: Position + Start Date (always required?)  
  - **b**: Contact Name + Email (always required?)  
  - **d**: Handover Method + Date (linked to `company_equipment`=true)  
  - **f**: Access Slot (linked to `normally_remote`=true)  

**Evidence for Rules:**  
1. **Company Equipment (`company_equipment`=true)**: Section **d** (handover method/date) was included. This suggests a possible rule: *If `company_equipment` is true, include section d*.  
2. **Normally Remote (`normally_remote`=true)**: Section **f** (access slot) was included. This suggests a possible rule: *If `normally_remote` is true, include section f*.  

**Unresolved Alternatives:**  
- **Support Requested (`support_requested`=true)**: No section addressing relocation support (e.g., `relocation_contact`, `relocation_deadline`) was included. This does not rule out a potential rule (e.g., *if `support_requested` is true, include section x*), as the catalog may lack such a section or other conditions apply.  
- **Cross-City Move (`cross_city_move`=false)**: No sections related to relocation logistics were included, but this does not confirm they are never required (e.g., if `cross_city_move`=true).  

**Limitations:**  
- A single example cannot establish *always* or *never* rules. For instance, section **d** might also appear when `company_equipment`=false in other cases.  
- Sections **a** and **b** may be universally required, but this requires testing with episodes where their fields are absent or conflicting.  

**Next Steps:**  
Test scenarios where `company_equipment`=false or `normally_remote`=false to validate whether sections d/f are conditionally required. Investigate if `support_requested`=true triggers additional sections not present here.
