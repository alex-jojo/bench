---
name: state-prediction-r12-h07
description: |
  Skill for Button Actions Based on Trajectory H07 with CD Toggle Reuse
---

### Skill for Button Actions Based on Trajectory H07

**Supported Rules:**
- **K2 (CD)**:  
  [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: Toggle CD track based on relationship state]  
  - *Evidence*:  
    - Step 2: CD is direct → removed.  
    - Step 6: CD is disconnected → added.  

- **K1 (AB)**:  
  - If the relationship between A and B is **indirect** (connected via other stations), pressing K1 **adds** AB.  
  - *Evidence*: Step 7 (before: A-D-B; after: AB added).  
  - *Unresolved*: When the relationship is **disconnected** (e.g., Step 1), the effect is inconsistent (AE added instead of AB). This may indicate an untested or unrelated action.  

- **K3 (BE)**:  
  - If the relationship between B and E is **disconnected**, pressing K3 **adds** BD (not BE).  
  - If the relationship is **indirect** (B-E connected via D), pressing K3 **removes** BD.  
  - *Evidence*:  
    - Step 4: BE disconnected → BD added.  
    - Step 5: BE indirect (B-D-E) → BD removed.  
  - *Unresolved*: The action does not directly affect the inspection pair BE, suggesting potential ambiguity in the rule.  

**Applicability:**  
- Rules for K2 and K3 are supported by observed transitions.  
- K1's behavior is partially supported (indirect → add AB) but inconsistent in disconnected cases.  

**Unresolved Cases:**  
- K1's effect when the relationship is disconnected (e.g., Step 1) is untested and inconsistent with the inspection pair.  
- K3's action (adding BD instead of BE) may not align with the inspection pair, requiring further validation.  

**Conclusion:**  
Pressing a button toggles the inspection pair's track based on its relationship (direct → remove, indirect/disconnected → add) **except** when the action affects unrelated tracks (e.g., K3 adding BD instead of BE). This skill prioritizes tested patterns but leaves ambiguity in untested scenarios.
