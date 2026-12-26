---
name: state-prediction-r08-h10
description: |
  Skill: Button Press Effects on Track Map with Reuse
---

### Skill: Button Press Effects on Track Map

**Observed Rules:**
- **K1 (AB)** toggles the presence of track AB based on pre-press connectivity.  
  - *Implementation*: [reuse skill: button-toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track based on connectivity]
- **K3 (BE)** removes track BE when present.  
  - *Implementation*: [reuse skill: button-toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track based on connectivity]
- **K2 (CD)** adds track AC when CD is already present.  
  - *Implementation*: [reuse skill: button-toggle-inspection-pair-track | when: K2 pressed | provides: toggle CD track based on connectivity]  
  - *Note*: Observed deviation (adding AC instead of CD) remains unresolved.

**Unresolved Cases:**
- **K1 (AB)** in step 2: Pressing K1 removed BD (not part of AB), contradicting the expected effect of toggling AB. This inconsistency may indicate an error in the trajectory or an untested edge case.  
- **K2 (CD)** in step 4: The addition of AC (not CD) when CD was already present lacks a clear rule, suggesting an untested possibility.  

**Applicability:**  
- The skill applies to the observed transitions in the trajectory using the core toggle logic from `button-toggle-inspection-pair-track`.  
- Unresolved cases (e.g., K1's effect in step 2, K2's addition of AC) remain untested and require further evidence to confirm or refute.  

**Citations:**  
- Trajectory H10, steps 1 (K1 adds AB), 3 (K3 removes BE), and 4 (K2 adds AC).  
- Contradictions in step 2 (K1 removes BD) and step 4 (K2 adds AC) are noted as unresolved.
