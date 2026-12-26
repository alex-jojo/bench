---
name: state-prediction-r12-h14
description: |
  Provisional Skill for Button Actions with CD Toggle Reuse
---

### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):**  
  - *If the relationship between A and B is **direct** (AB exists), remove AB.*  
  - *If the relationship is **indirect** (A and B connected via other stations), add AB.*  
  *(Observed in H14: Step 2 [indirect → add AB], Step 5 [direct → remove AB].)*  

- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: pre-press relationship between C and D | provides: toggle CD track based on connectivity]

- **K3 (BE):**  
  - *If the relationship between B and E is **direct** (BE exists), add AD.*  
  - *If the relationship is **disconnected** (no path), add BD.*  
  - *If the relationship is **indirect** (B and E connected via other stations), remove BD.*  
  *(Observed in H14: Step 1 [direct → add AD], Step 6 [disconnected → add BD], Step 8 [indirect → remove BD].)*  

**Unresolved Cases:**
- **K2 (CD):** Previously unexplained indirect cases (e.g., Step 4 in H14) are now resolved by the shared `toggle-cd-track` skill, which adds CD if disconnected/indirect and removes it if direct.  

**Evidence Summary:**  
- Rules for K1 and K3 remain unchanged and are supported by H14 steps.  
- K2 now fully delegates to `toggle-cd-track`, resolving prior ambiguity about indirect cases.  

**Skill Application:**  
Apply the above rules to predict edits based on the inspection pair’s relationship (direct/indirect/disconnected) before each button press.
