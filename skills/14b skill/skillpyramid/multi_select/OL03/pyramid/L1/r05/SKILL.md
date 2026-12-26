---
name: multi-select-ol03-r05
description: |
  Provisional Skill using rule-based section selection engine
---

### Provisional Skill

**Rule 1:** [reuse skill: section-selection-rule-engine | when: onboarding work order processing | provides: required section mapping]

**Unresolved Cases:**  
- The inclusion of "d" (Equipment handover) despite company_equipment = false.  
- The reward for "y" (Anniversary benefit) without explicit justification.  

**Trajectory IDs:** R05  
**Observations:** The draft failed to include required sections (e, f) and included unvalidated sections (d, x, y).
