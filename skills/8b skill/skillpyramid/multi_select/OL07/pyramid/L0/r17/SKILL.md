---
name: multi-select-ol07-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** When `cross_city_move` is true, include sections **a**, **b**, and **e**.  
- **Inclusion Evidence:**  
  - **Section a** (position, start date): Always required (confirmed by the successful draft in this case).  
  - **Section b** (contact name/email): Required for cross-city moves (aligned with `cross_city_move: true`).  
  - **Section e** (relocation contact/deadline): Required for cross-city moves (aligned with `cross_city_move: true`).  
- **Excluded Possibilities:**  
  - **Section d** (company equipment): Not included here, but `company_equipment: true` does not trigger it in this case.  
  - **Section c** (training): Not included, as `cohort_training: false` and `training_session` is not referenced.  
- **Unresolved Alternatives:**  
  - Could `support_requested: false` influence section **e**? This case does not test this interaction.  
  - Could `normally_remote: false` affect section **a**? No evidence here.  

**Trajectory ID R17** confirms the rule applies when `cross_city_move` is true, but further testing is needed for edge cases (e.g., `support_requested: true`).
