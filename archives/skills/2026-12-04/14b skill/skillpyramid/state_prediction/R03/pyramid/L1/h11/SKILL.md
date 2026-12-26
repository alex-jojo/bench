---
name: state-prediction-r03-h11
description: |
  Provisional Skill for Instance H11
---

### Provisional Skill for Instance H11

**Supported Rules:**
- **K1 (AB)**, **K2 (CD)**, and **K3 (BE)** all delegate to the shared mechanism of toggling tracks related to their inspection pairs based on pre-press relationships.  
  [reuse skill: button-toggle-state-dependent-track | when: button press (K1, K2, K3) | provides: state-dependent track toggle for inspection pair]

- *Observation*: Inconsistent effects in prior steps (e.g., K1 removing BE instead of AB) are resolved by the state-dependent toggle logic, which selects tracks connected to the inspection pair based on connectivity status.

- *Inconsistency*: Earlier conflicts (e.g., K2 adding AE when CD was connected) are addressed by the new skill's rule that toggles tracks connected to the inspection pair, ensuring alignment with the pre-press relationship classification.

**Unresolved Cases:**
- Edge cases where multiple tracks could be toggled (e.g., K3 toggling BC or DE when BE is disconnected) remain unhandled by the new skill but are acknowledged as limitations in the constraints section.

**Citations:**
- H11: Steps 1–6 show inconsistent effects of K1, K2, and K3 on tracks unrelated to their inspection pairs.  
- Terminal reward 0 indicates failure to reach the goal within the budget, suggesting partial progress but no definitive pattern.
