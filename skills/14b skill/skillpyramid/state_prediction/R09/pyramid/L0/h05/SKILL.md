---
name: state-prediction-r09-h05
description: |
  Skill: Button Actions Based on Inspection Pair Relationships
---

### Skill: Button Actions Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - If the relationship between A and B is **disconnected**, the button removes a track connected to A (e.g., AE in trajectory H05, step 2).  
  - If the relationship is **indirect**, the button adds the direct track AB (e.g., trajectory H05, step 7).  

- **K2 (CD):**  
  - If the relationship between C and D is **direct**, the button removes the track CD (e.g., trajectory H05, step 3).  
  - If the relationship is **disconnected**, the button adds a track connecting D to a neighbor of C (e.g., BD in step 5).  
  - If the relationship is **indirect**, the button adds a track connecting A to C (e.g., AC in step 6).  

- **K3 (BE):**  
  - If the relationship between B and E is **disconnected**, the button adds the direct track BE (e.g., trajectory H05, step 4).  
  - If the relationship is **direct**, the button removes a track connected to B (e.g., BC in step 8).  
  - If the relationship is **indirect**, the button removes a track connected to A (e.g., AD in step 1).  

**Applicability:**  
These rules apply based on the pre-press relationship of the inspection pair (direct/indirect/disconnected). However, the edit target (track to add/remove) is not always the inspection pair itself but may involve other stations, depending on the map state.  

**Unresolved Cases:**  
- **K2 (CD):** When the relationship is indirect (e.g., C connected to B, D isolated), the button adds a non-inspection pair track (AC). This suggests a heuristic to improve connectivity rather than strictly toggling CD.  
- **K1 (AB):** The rule to remove a track connected to A in disconnected states (step 2) is untested in other scenarios.  

**Evidence:**  
- Trajectory H05, steps 1–8 confirm these patterns.  
- No conflicting observations in this trajectory.  

**Limitations:**  
- The rules are provisional and may not generalize beyond this instance.  
- Further testing is needed to validate consistency across different map states.
