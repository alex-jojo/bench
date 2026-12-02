---
name: state-prediction-r02-h16
description: |
  Applies track toggle and connectivity classification logic for button presses on inspection pairs
---

### Skill Output

**Skill:**  
[reuse skill: track-toggle-and-connectivity-classification | when: button press on inspection pair | provides: track toggle + connectivity classification]

**Applicability:**  
This rule applies to all button presses (K1, K2, K3) based on the inspection_pairs mapping. It is supported by the trajectory H16, where:  
- Pressing **K3 (BE)** added a direct track when the pair was **indirectly connected** (via C) in step 1.  
- Pressing **K3 (BE)** added a direct track when the pair was **disconnected** (no path) in step 4.  
- Pressing **K2 (CD)** removed the direct track when the pair was **directly connected** in step 3.  

**Unresolved Cases:**  
- If the pair is **indirectly connected** but the button press does not change the relationship (e.g., adding an alternative route), the rule may not apply. However, the trajectory does not provide such evidence.  
- If the pair is **directly connected** but the button press fails to remove the track (e.g., due to a system error), the rule may not hold. However, the trajectory confirms the expected toggling behavior.  

**Citations:**  
- Trajectory H16: Steps 1, 3, and 4 demonstrate the toggle behavior for K1, K2, and K3.  
- Observations confirm that the relationship before the press (direct, indirect, disconnected) determines the effect of the button press.
