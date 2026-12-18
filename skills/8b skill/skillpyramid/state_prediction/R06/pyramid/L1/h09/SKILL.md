---
name: state-prediction-r06-h09
description: |
  Skill: Button Effect and Relationship Classification with Reuse
---

### Skill: Button Effect and Relationship Classification

**Rules:**
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Applicability:**  
- **K1 (AB):**  
  - Pre-press: Direct (AB exists in initial state).  
  - Post-press: Toggles AB.  
- **K2 (CD):**  
  - Pre-press: Indirect (CD absent, but C and D connected via A).  
  - Post-press: Toggles CD.  
- **K3 (BE):**  
  - Pre-press: Direct (BE exists in initial state).  
  - Post-press: Toggles BE.  

**Workflow:**  
1. [reuse skill: track-presence-connectivity-check | when: pre-press inspection pair evaluation | provides: direct/indirect/disconnected classification]  
2. Apply button-specific toggle rules (K1/K2/K3) to the inspection pair track.  

**Verification:**  
- Confirm classification matches track state and connectivity via the reused skill.  
- Validate against observed trajectory data (e.g., initial state of CD being absent and disconnected).  

**Constraints / Guardrails:**  
- Relies on accurate track state input for classification.  
- Assumes undirected tracks (AB and BA are equivalent).  
- Does not account for button press effects, only pre-press state.
