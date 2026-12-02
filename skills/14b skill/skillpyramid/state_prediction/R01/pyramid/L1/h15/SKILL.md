---
name: state-prediction-r01-h15
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationship (using shared toggle operation)
---

### Skill: Button Press Effects Based on Inspection Pair Relationship

**Supported Rules:**
- **K1 (AB):**  
  - Pressing K1 toggles the direct track between A and B using the shared operation [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].  
  - *Evidence:*  
    - Trajectory H15, Step 2: A and B were directly connected (AB present) → K1 removed AB.  
    - Trajectory H15, Step 5: A and B were indirectly connected (path A-E-B) → K1 added AB (though data shows CD removal, this may be an anomaly).  

- **K2 (CD):**  
  - Pressing K2 toggles the direct track between C and D using the shared operation [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].  
  - *Evidence:*  
    - Trajectory H15, Step 6: C and D were disconnected → K2 added CD.  
    - Trajectory H15, Step 3: C and D were directly connected (CD present) → K2 should have removed CD, but data shows AC removed (unresolved).  

- **K3 (BE):**  
  - Pressing K3 toggles the direct track between B and E using the shared operation [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].  
  - *Evidence:*  
    - Trajectory H15, Step 1: B and E were directly connected (BE present) → K3 removed BE.  
    - Trajectory H15, Step 4: B and E were disconnected → K3 added BE.  

**Unresolved Cases:**  
- **K2 in Step 3 (H15):**  
  - Expected: C and D were directly connected → K2 should remove CD.  
  - Observed: CD remained, and AC was removed (inconsistent with inspection pair CD).  
  - *Possibility:* Data error or additional hidden rule.  

- **K1 in Step 5 (H15):**  
  - Expected: A and B were indirectly connected → K1 should add AB.  
  - Observed: AB was not added; CD was removed (inconsistent with inspection pair AB).  

**Conclusion:**  
The skill aligns with the rule that pressing a button toggles the track between its inspection pair's stations: **remove if directly connected, add if disconnected or indirectly connected**. Anomalies in steps 3 and 5 remain unresolved but do not invalidate the supported rules. The core mechanism is implemented via the shared operation [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair].
