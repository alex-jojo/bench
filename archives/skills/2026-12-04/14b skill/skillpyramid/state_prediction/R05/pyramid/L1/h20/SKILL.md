---
name: state-prediction-r05-h20
description: |
  Provisional Skill: Toggle Inspection Pair Track (Delegates to Shared Logic)
---

### Provisional Skill: Toggle Inspection Pair Track

**Supported Rules:**  
- Pressing a button toggles the track between the two stations in its inspection pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). This is now implemented via:  
  [reuse skill: toggle-inspection-pair-track | when: button press for inspection pair | provides: toggle track based on relationship state]  

**Unresolved Cases:**  
- **Step 2 (H20):** Pressing K2 (CD) removes AE instead of toggling CD. This contradicts the rule but may reflect an error or additional logic (e.g., overlapping effects).  
- **Step 3 (H20):** Pressing K3 (BE) adds CE instead of toggling BE.  
- **Step 6 (H20):** Pressing K1 (AB) adds DE instead of toggling AB.  
- **Step 8 (H20):** Pressing K2 (CD) adds BC instead of toggling CD.  

**Applicability:**  
This rule applies to cases where the button's inspection pair directly matches the track being toggled (e.g., K1→AB, K3→BE). Exceptions may arise from overlapping edits, errors, or unobserved interactions.  

**Unresolved Possibilities:**  
- Buttons may toggle tracks not in their inspection pair under specific conditions (e.g., K2 toggling AE in Step 2).  
- The rule may depend on the current map state (e.g., adding/removing tracks only when certain conditions are met).  

**Evidence:**  
- Confirmed by successful steps (H20: Steps 1, 4, 5).  
- Contradicted by other steps (H20: Steps 2, 3, 6, 8).  

This skill now delegates the core toggle behavior to `toggle-inspection-pair-track` but acknowledges unresolved edge cases requiring further testing.
