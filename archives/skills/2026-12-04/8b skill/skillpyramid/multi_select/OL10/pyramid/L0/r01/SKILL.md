---
name: multi-select-ol10-r01
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  
**Supported Rules**:  
1. **Relocation Sections (Section E)** are required when `cross_city_move` is true, regardless of `support_requested`.  
   - *Evidence*: In R01, `cross_city_move` is true, and section E (relocation contact/deadline) was included. The submission failed due to missing sections, implying relocation-related fields are mandatory for cross-city moves.  
   - *Unresolved*: The reference includes section D ("relocation support"), but it was not written. `support_requested` is false, but cross-city moves may still require relocation details.  

2. **Remote Work Sections (Section A)** are required when `normally_remote` is true.  
   - *Evidence*: Section A (position/start_date) was included, aligning with `normally_remote` being true.  
   - *Unresolved*: The reference includes "access_slot" and "benefit_name" (section F), but these were not written. Their inclusion depends on untested rules (e.g., if `normally_remote` triggers additional fields).  

**Excluded Possibility**:  
- Section B (contact info) is always required, as it was included and rewarded. No evidence rules out its necessity.  

**Unresolved Alternatives**:  
- Whether `normally_remote` requires additional fields (e.g., "access_slot" in section F).  
- Whether `cross_city_move` necessitates section D ("relocation support") even if `support_requested` is false.  

**Citation**: Trajectory R01 (steps 1–3, submission reward 0). The draft omitted sections likely tied to cross-city moves and remote work, suggesting incomplete policy application.
