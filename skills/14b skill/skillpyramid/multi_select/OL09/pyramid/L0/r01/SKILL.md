---
name: multi-select-ol09-r01
description: |
  Provisional Skill: Onboarding Section Inclusion Based on Cross-City Move
---

### Provisional Skill: Onboarding Section Inclusion Based on Cross-City Move

**Supported Rule**:  
When `cross_city_move` is **true**, include **section e** (relocation contact and deadline). This is evidenced by the successful inclusion of section e in trajectory `R01`, where `cross_city_move: true` and the relocation details were explicitly required.

**Applicability**:  
- **Section e** is required if `cross_city_move` is true.  
- Other sections (a, b, f) were included in this case but may depend on other attributes (e.g., `normally_remote`, `training_session`). No definitive rule is established for them here due to limited evidence.  

**Unresolved Alternatives**:  
- **Untested possibilities**: Whether `support_requested` or `company_equipment` influence section inclusion (e.g., equipment-related sections might be excluded if `company_equipment: false`).  
- **Evidence rules out**: Sections unrelated to relocation (e.g., training details) were not included here, but this may not generalize without further data.  

**Caveat**:  
A single example cannot confirm always/never rules. For instance, `normally_remote: true` might affect access-related sections (e.g., section f), but this remains unresolved.  

**Reference**:  
Trajectory `R01` (task_success: true) confirms section e's inclusion when `cross_city_move: true`. Other sections require further analysis across episodes.
