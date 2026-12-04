---
name: state-prediction-r08-h05
description: |
  Skill: Button Press Effects on Track Toggles with Shared Operation
---

### Skill: Button Press Effects on Track Toggles with Shared Operation

**Supported Rules:**  
- **K1 (AB)**: [reuse skill: button-toggle-inspection-pair-track | when: AB inspection pair | provides: toggle AB track based on pre-press connectivity]  
- **K2 (CD)**: [reuse skill: button-toggle-inspection-pair-track | when: CD inspection pair | provides: toggle CD track based on pre-press connectivity]  
- **K3 (BE)**: [reuse skill: button-toggle-inspection-pair-track | when: BE inspection pair | provides: toggle BE track based on pre-press connectivity]  

**Applicability:**  
- Each button press delegates to the shared operation of toggling the inspection pair's track based on pre-press connectivity.  
- The action (add/remove) is determined by the shared skill's logic, not explicitly reimplemented here.  

**Unresolved Cases:**  
- Step 3 (H05): Pressing K2 (CD) removes BC instead of toggling CD. This contradicts the rule but may reflect data inconsistency or an unobserved interaction.  
- Step 4 (H05): Pressing K3 (BE) fails to add BE when absent, suggesting a possible error in the recorded state or an untested edge case.  

**Conclusion:**  
The button presses delegate to the shared operation of toggling inspection pair tracks. Discrepancies in steps 3 and 4 may require further validation but do not invalidate the core rule. Use this skill to predict track changes based on the inspection pair and its current presence, with the shared logic encapsulated in `button-toggle-inspection-pair-track`.
