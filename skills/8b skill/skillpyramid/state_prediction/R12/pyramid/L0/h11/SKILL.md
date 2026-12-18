---
name: state-prediction-r12-h11
description: |
  Skill: Track Toggle via Inspection Pairs
---

### Skill: Track Toggle via Inspection Pairs

**Supported Rules:**
- **K1 (AB):** Toggles the AB track.  
  - **Pre-press relationship:**  
    - *Direct* if AB is present.  
    - *Disconnected* if AB is absent.  
- **K2 (CD):** Toggles the CD track.  
  - **Pre-press relationship:**  
    - *Direct* if CD is present.  
    - *Disconnected* if CD is absent.  
- **K3 (BE):** Toggles the BE track.  
  - **Pre-press relationship:**  
    - *Direct* if BE is present.  
    - *Disconnected* if BE is absent.  

**Applicability:**  
Each button press applies a deterministic toggle to the track between its assigned pair (e.g., K1 toggles AB). The pre-press relationship is determined by the presence of the track between the pair.  

**Unresolved Cases:**  
- **Indirect connections:** The skill does not account for indirect routes (e.g., A-E via C). The relationship classification is strictly based on direct tracks, as per the problem's definition.  
- **Untested scenarios:** If a track is removed and another route exists (e.g., BE removed but A-C-D-E), the relationship between B and E would still be *disconnected* unless a new direct track is added.  

**Evidence from Trajectory H11:**  
- **K2 (CD):** Added CD (disconnected → direct), then removed it (direct → disconnected).  
- **K3 (BE):** Removed BE (direct → disconnected), then added it (disconnected → direct).  
- **K1 (AB):** Added AB (disconnected → direct), then removed it (direct → disconnected).  

This confirms the rule that the pre-press relationship is determined by the direct track's presence.
