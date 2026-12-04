---
name: state-prediction-r04-h19
description: |
  Skill: Button Press Effects Based on Pair Classification with Toggle Delegation
---

### Skill: Button Press Effects Based on Pair Classification with Toggle Delegation

**Observed Rules:**
- **K1 (AB):** [reuse skill: track-toggle-inspection-pair | when: AB relationship state | provides: toggle AB track]
- **K2 (CD):** [reuse skill: track-toggle-inspection-pair | when: CD relationship state | provides: toggle CD track]
- **K3 (BE):** [reuse skill: track-toggle-inspection-pair | when: BE relationship state | provides: toggle BE track]

**Applicability:**
- These rules apply to the observed trajectory H19. For example:
  - In H19's step 3, pressing **K3** when BE was direct removed BE.
  - In H19's step 6, pressing **K3** when BE was disconnected added BE.
  - In H19's step 4, pressing **K2** when CD was disconnected added CD.
  - In H19's step 5, pressing **K2** when CD was direct removed CD.
  - In H19's step 1, pressing **K1** when AB was direct removed AB.

**Unresolved Cases:**
- **K1**'s behavior when the pair is indirect or disconnected is untested.
- **K2**'s behavior when the pair is indirect is untested.
- The choice of which track to add/remove (e.g., CE/DE) when the pair is direct or disconnected may depend on other factors not captured in the data.

**Conclusion:**
Pressing a button now delegates the core toggle logic to `track-toggle-inspection-pair`, which handles adding/removing the inspection pair's track based on pre-press relationship. Secondary track modifications (e.g., adding CE/DE) remain as unresolved cases and are not covered by this delegation.
