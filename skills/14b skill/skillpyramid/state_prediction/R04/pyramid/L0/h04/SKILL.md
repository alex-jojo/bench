---
name: state-prediction-r04-h04
description: |
  Provisional Skill for Trajectory H04
---

### Provisional Skill for Trajectory H04

**Observed Rules:**
- **K1 (AB)**: When the relationship between A and B is *disconnected*, **add** the direct track **AB** (e.g., step 5). When the relationship is *indirect*, **remove** a track connected to A (e.g., AD in step 3).
- **K2 (CD)**: When the relationship between C and D is *indirect* (e.g., connected via B), **remove** a track that forms the indirect connection (e.g., BD in step 1). When the relationship is *disconnected*, **add** the direct track **CD** (e.g., step 4).
- **K3 (BE)**: When the relationship between B and E is *disconnected*, **add** a track connected to E (e.g., DE in step 2). When the relationship is *indirect*, **add** a track that strengthens connectivity (e.g., AC in step 6).

**Unresolved Cases:**
- **K3 (BE)**: The action (e.g., adding DE or AC) does not consistently target the inspection pair (BE) but instead connects to E or A/C. This suggests the rule may depend on the broader map state or a missing pattern.
- **K1 (AB)**: Inconsistent actions (removing vs. adding) when the relationship is *disconnected* (steps 3 vs. 5), possibly due to differing map states or untested scenarios.

**Evidence:**
- **K1**: Step 5 (disconnected → add AB), step 3 (disconnected → remove AD).
- **K2**: Step 1 (indirect → remove BD), step 4 (disconnected → add CD).
- **K3**: Step 2 (disconnected → add DE), step 6 (indirect → add AC).

**Conclusion:**  
The skill prioritizes adding the inspection pair’s direct track when the relationship is *disconnected* (K1, K2) or removing a track that forms an indirect connection (K2). For K3, actions target peripheral tracks connected to the inspection pair’s stations, but this requires further testing.
