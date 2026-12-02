---
name: state-prediction-r01-h01
description: |
  Provisional Skill for Instance with Shared Track Toggle Operation
---

### Provisional Skill for Instance

**Skill:**  
- **K1 (AB):**  
  - *Pressing K1 delegates to [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle between inspection pair]*  

- **K2 (CD):**  
  - *Pressing K2 delegates to [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle between inspection pair]*  

- **K3 (BE):**  
  - *Pressing K3 delegates to [reuse skill: toggle-inspection-pair-track | when: button press | provides: track toggle between inspection pair]*  

**Notes:**  
- Original implementation had speculative rules for K2/K3 due to inconsistent pair relationships (e.g., K2 affecting AD instead of CD).  
- Now standardized to use shared track toggle operation for all buttons per inspection_pairs mapping (AB for K1, CD for K2, BE for K3).  
- Discrepancies in historical trajectories (e.g., H01 step 2/4) suggest potential mapping errors or edge case exceptions requiring further validation.  

## Constraints / Guardrails
- Inspection pair mapping must strictly follow {"K1": "AB", "K2": "CD", "K3": "BE"}  
- This skill assumes the shared toggle operation correctly implements direct track addition/removal between assigned pairs  
- Historical anomalies (e.g., K2 modifying AD instead of CD) remain as unresolved edge cases needing verification
