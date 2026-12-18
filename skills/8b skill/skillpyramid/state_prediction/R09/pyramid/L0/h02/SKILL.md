---
name: state-prediction-r09-h02
description: |
  Toggle Inspection Pair Track Based on Pre-Press Relationship with Subset Reuse
---

### Skill: Toggle Inspection Pair Track Based on Pre-Press Relationship

**Supported Rules:**
- **Rule K1 (AB):** If AB is present (direct), remove it; if absent (disconnected), add it.  
- **Rule K2 (CD):** If CD is present (direct), remove it; if absent (disconnected), add it.  
- **Rule K3 (BE):** [reuse skill: state-prediction-r09-h01 | when: indirect | provides: direct track addition]

**Applicability:**
- The button press toggles the track between the inspection pair.  
- The pre-press relationship (direct, indirect, disconnected) determines the action:  
  - **Direct (track exists):** Track is removed.  
  - **Disconnected (track absent):** Track is added.  
  - **Indirect (connected via other stations):** [reuse skill: state-prediction-r09-h01 | when: indirect | provides: direct track addition]

**Unresolved Cases:**
- **Indirect Connections:** If the inspection pair is connected indirectly (e.g., A-B via C), pressing the button delegates to the narrower rule in `state-prediction-r09-h01` to add a direct track.  
- **Unexpected Track Changes:** In the trajectory, pressing K2 (CD) in step 2 adds AC instead of CD, contradicting the rule. This suggests potential ambiguity or unobserved rules (e.g., secondary effects or interactions with other tracks).  

**Evidence from Trajectory H02:**
- **Step 1 (K2):** CD is present → removed (direct → disconnected).  
- **Step 2 (K2):** CD is absent → added (disconnected → direct).  
- **Step 3 (K3):** BE is absent → added (disconnected → direct).  
- **Step 4 (K1):** AB is absent → added (disconnected → direct).  
- **Step 5 (K3):** BE is present → removed (direct → disconnected).  
- **Step 6 (K1):** AB is absent → added (disconnected → direct).  
- **Step 7 (K1):** AB is present → removed (direct → disconnected).  

**Conclusion:**  
The skill delegates indirect cases to `state-prediction-r09-h01` while retaining its own rules for direct/disconnected states. This preserves specificity for direct cases while leveraging the narrower rule for indirect transitions.
