---
name: state-prediction-r11-h10
description: |
  Provisional Skill for Instance H10 using track toggle operation
---

### Provisional Skill for Instance H10

**Supported Rules:**
- **K1 (AB)**: [reuse skill: track-toggle-inspection-pair | when: button press for AB pair | provides: toggle AB track presence]
- **K2 (CD)**: [reuse skill: track-toggle-inspection-pair | when: button press for CD pair | provides: toggle CD track presence]
- **K3 (BE)**: [reuse skill: track-toggle-inspection-pair | when: button press for BE pair | provides: toggle BE track presence]  

**Applicability:**  
Each button press directly affects its assigned track (AB, CD, or BE) by delegating to the shared toggle operation. Other tracks remain unchanged.  

**Unresolved Cases:**  
- The first step (H10, Step 1) shows CD remaining after K2 was pressed, which conflicts with the toggle rule. This may indicate a data inconsistency or an unobserved interaction.  
- The second step (H10, Step 2) shows CE removed when K3 was pressed, which violates the rule that only BE should be toggled. This suggests an untested possibility or data error.  

**Conclusion:**  
The skill is **"Pressing a key toggles the assigned track (AB, CD, or BE)"**, supported by consistent steps in the trajectory (e.g., K1 removing/re-adding AB, K2 removing/re-adding CD, K3 adding/removing BE). Conflicts in specific steps (H10, Steps 1 and 2) remain unresolved but do not invalidate the core rule.
