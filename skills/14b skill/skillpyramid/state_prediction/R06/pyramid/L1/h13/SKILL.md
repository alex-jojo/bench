---
name: state-prediction-r06-h13
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - *If A and B are disconnected* (no direct or indirect path), **add AB**.  
  - *Example:* In trajectory H13, pressing K1 when A and B were disconnected added AB directly.

- **K2 (CD):**  
  - *If C and D are indirectly connected* (e.g., via A), **remove a track connected to C or D** (e.g., AC or AD).  
  - *If C and D are disconnected*, **add a track connected to C or D** (e.g., DE or CE).  
  - *Example:* In H13, pressing K2 when C-D were indirectly connected (via A) removed AC; later, when disconnected, it added DE (connected to D).

- **K3 (BE):**  
  [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

**Applicability:**  
These rules apply when the inspection pair’s relationship (direct/indirect/disconnected) matches the observed conditions. The action targets a track connected to the inspection pair’s stations (e.g., C or D for K2).

**Unresolved Cases:**  
- For K2, the choice of which track to add/remove (e.g., AC vs. AD, DE vs. CE) depends on the current map state, not a fixed rule.  
- No evidence yet for K2’s behavior when C-D are directly connected (e.g., if CD already exists).  

**Trajectory Evidence:**  
- H13: K2 removed AC (indirect C-D), added DE (disconnected C-D).  
- H13: K1 added AB (disconnected A-B).  
- H13: K3 removed BE (direct B-E).  

**Conclusion:**  
The button actions modify tracks connected to the inspection pair’s stations, with the operation (add/remove) determined by the pre-press relationship. This skill generalizes the observed behavior in H13.
