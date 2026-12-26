---
name: state-prediction-r01-h03
description: |
  Provisional Skill for Instance H03 with Track Toggle Reuse
---

### Provisional Skill for Instance H03

**Supported Rules:**
- **K3 (BE):**  
  - When the relationship between **B** and **E** is **direct** or **disconnected**, [reuse skill: track-toggle-based-on-relationship | when: button press | provides: toggle BE track based on pre-press relationship state].  
  - When the relationship is **indirect**, [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

- **K1 (AB):**  
  - When the relationship between **A** and **B** is **direct** or **disconnected**, [reuse skill: track-toggle-based-on-relationship | when: button press | provides: toggle AB track based on pre-press relationship state].  
  - When the relationship is **indirect**, [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

- **K2 (CD):**  
  - When the relationship between **C** and **D** is **direct** or **disconnected**, [reuse skill: track-toggle-based-on-relationship | when: button press | provides: toggle CD track based on pre-press relationship state].  
  - When the relationship is **indirect**, [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]

**Unresolved Cases:**
- The edit for **K1 (AB)** when the relationship is indirect (removing **CD**) lacks a clear pattern and may require further validation.  
- The edit for **K2 (CD)** when the relationship is direct (removing **AC**) is unexplained in terms of how the inspection pair (CD) maps to the target track (AC).  

**Applicability:**  
- Direct and disconnected cases are now governed by the `track-toggle-based-on-relationship` skill.  
- Indirect cases are delegated to the `indirect-path-modification` skill.  

**Trajectory IDs:** H03 (steps 1–4).
