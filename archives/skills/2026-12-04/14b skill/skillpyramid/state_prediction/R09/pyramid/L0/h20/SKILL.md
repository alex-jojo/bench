---
name: state-prediction-r09-h20
description: |
  Provisional Skill for Instance H20
---

### Provisional Skill for Instance H20

**Supported Rules:**  
- **Button press effect**: When a button is pressed, it toggles the track between its assigned pair (from `inspection_pairs`) based on the pre-press relationship between the pair:  
  - **Direct**: If the pair is directly connected (track exists), the button press **removes** the track.  
  - **Indirect/Disconnected**: If the pair is not directly connected (indirect or disconnected), the button press **adds** the track.  

**Evidence from Trajectory H20:**  
1. **K2 (CD) removes CD** (step 1): CD was present (direct), so pressing K2 removed it.  
2. **K3 (BE) adds BE** (step 3): BE was disconnected, so pressing K3 added it.  
3. **K1 (AB) adds AB** (step 5): AB was disconnected (via C), so pressing K1 added it.  
4. **K3 (BE) removes BE** (step 6): BE was present (direct), so pressing K3 removed it.  

**Unresolved Cases:**  
- **Step 2 (K2 adds BD instead of CD)**: The button press for K2 (CD) added BD, which is not the assigned pair. This contradicts the rule and suggests either an error in the data or an untested edge case.  
- **Step 4 (K2 adds AC instead of CD)**: Similarly, the button press for K2 (CD) added AC, which is unrelated to the assigned pair. This may indicate a misclassification or an untested interaction.  

**Applicability:**  
- The rule holds for steps where the assigned pair's relationship is direct or disconnected.  
- Unresolved cases (steps 2 and 4) require further observation to confirm whether the button press affects non-assigned tracks or if the relationship classification was incorrect.  

**Conclusion:**  
Pressing a button toggles the track between its assigned pair based on the pre-press relationship (direct → remove, indirect/disconnected → add). Unresolved cases (steps 2 and 4) suggest potential exceptions or data inconsistencies.  

---  
**Citations:**  
- Trajectory H20, steps 1, 3, 5, 6 support the rule.  
- Steps 2 and 4 remain unexplained under the current hypothesis.
