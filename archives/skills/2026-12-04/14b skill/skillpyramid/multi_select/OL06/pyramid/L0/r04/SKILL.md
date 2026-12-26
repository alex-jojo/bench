---
name: multi-select-ol06-r04
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusion Rules (from R04):**  
- **Section a (Position & Start Date):** Always required.  
- **Section b (Contact Info):** Always required.  
- **Section c (Training Session & Date):** Included when `cohort_training` is **true** (observed here).  
- **Section d (Handover Method & Date):** Always required.  
- **Section f (Access Slot):** Always required.  

**Excluded Possibilities (from R04):**  
- **Relocation Sections (e.g., relocation_contact, deadline):** Not included when `cross_city_move` is **false** and `support_requested` is **false** (as in this case).  
- **Company Equipment Sections:** Not included when `company_equipment` is **true** (no evidence of such a section in this catalog).  

**Unresolved Alternatives:**  
- **Normally Remote Status (`normally_remote`):** No sections in this example depend on this flag (e.g., remote work arrangements or equipment).  
- **Company Equipment (`company_equipment`):** No catalog section explicitly tied to this flag in the observed trajectory.  

**Policy Note:** A single episode cannot confirm universal rules. For example, `company_equipment` might trigger a section in other cases, or `normally_remote` might affect sections not present here. Always verify against the full catalog and policy.
