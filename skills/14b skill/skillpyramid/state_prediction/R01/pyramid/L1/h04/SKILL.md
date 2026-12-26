---
name: state-prediction-r01-h04
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships (with reuse)
---

### Skill: Button Press Effects Based on Inspection Pair Relationships (with reuse)

**Supported Rules:**  
[reuse skill: track-toggle-based-on-relationship | when: button press with inspection pair | provides: modify track based on pre-press relationship]

**Unresolved Cases:**  
- **K2 (CD):** No evidence for "direct" relationship (C and D already connected via CD).  
- **K1 (AB):** No evidence for "indirect" or "disconnected" relationships.  
- **K3 (BE):** No evidence for "direct" or "indirect" relationships.  

**Trajectory Evidence:**  
- **H04:**  
  - Step 1: K2 (CD) on disconnected → add BC (via [reuse skill: track-toggle-based-on-relationship | when: disconnected | provides: add track]).  
  - Step 3: K2 (CD) on indirect → add AD (via indirect-path-modification).  
  - Step 4: K1 (AB) on direct → remove AB (via [reuse skill: track-toggle-based-on-relationship | when: direct | provides: remove track]).  
  - Step 5: K3 (BE) on disconnected → add BE (via [reuse skill: track-toggle-based-on-relationship | when: disconnected | provides: add track]).  

**Conclusion:**  
The [reuse skill: track-toggle-based-on-relationship] handles direct/disconnected cases by adding/removing the inspection pair's track. Indirect cases remain untested and require indirect-path-modification. Original specific rules are now encapsulated in the reused skill.
