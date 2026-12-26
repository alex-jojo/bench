---
name: state-prediction-r06-h19
description: |
  Provisional Skill for Instance H19 with BE toggle reuse
---

### Provisional Skill for Instance H19

**Supported Rules:**
- **K1 (AB)**: Toggles the direct track between A and B.  
  - *Observation*: In step 5, pressing K1 added AB (direct), and in step 8, pressing K1 removed AB (direct).  
  - *Applicability*: Confirmed when the pair is direct or indirect.  
- **K3 (BE)**: [reuse skill: button-toggle-be-track | when: K3 pressed | provides: toggle BE track]  
  - *Observation*: In step 4, pressing K3 removed BE (direct), and in step 6, pressing K3 added BE (direct).  
  - *Applicability*: Confirmed when the pair is direct or indirect.  

**Unresolved Cases:**
- **K2 (CD)**: The effect is inconsistent with the inspection pair.  
  - *Observation*: In step 1, pressing K2 added DE (not CD); in step 2, pressing K2 removed DE (not CD); in step 7, pressing K2 added BC (not CD).  
  - *Untested Possibility*: K2 might toggle a different track (e.g., DE or BC) in specific contexts.  
  - *Ruled Out*: K2 does not toggle CD in the observed steps (e.g., step 1: CD absent, but DE added instead).  

**Classification Before First Press (Initial State):**
- **K1 (AB)**: Indirect (A and B are connected via E or C).  
- **K2 (CD)**: Disconnected (C and D have no route).  
- **K3 (BE)**: Direct (BE is present).  

**Conclusion:**  
K1 and K3 reliably toggle their assigned tracks (AB and BE). K2’s behavior is ambiguous and does not align with the inspection pair CD. Further evidence is needed to confirm K2’s effect.
