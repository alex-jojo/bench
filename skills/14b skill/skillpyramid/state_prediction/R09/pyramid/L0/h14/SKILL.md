---
name: state-prediction-r09-h14
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationship
---

### Skill: Button Press Effects Based on Inspection Pair Relationship

**Supported Rules:**
- **K1 (AB):**
  - **Disconnected:** Removes a track connected to A or B (e.g., AE in H14-step2).
  - **Direct:** Adds a track connected to A or B (e.g., DE in H14-step8).
- **K2 (CD):**
  - **Disconnected:** Adds a track connected to C or D (e.g., BD in H14-step3, AC in H14-step4).
  - **Direct:** Removes the CD track (H14-step1).
- **K3 (BE):**
  - **Disconnected:** Adds the BE track (H14-step5).
  - **Direct:** Removes a track connected to B or E (e.g., BC in H14-step7).

**Applicability:**
- These rules are derived from the trajectory H14, where button presses consistently modified tracks connected to the inspection pair's stations based on their relationship (direct/disconnected). For example, K2 added BD (connected to D) when CD was disconnected and removed CD when it was direct.

**Unresolved Cases:**
- The exact track to add/remove when multiple options exist (e.g., K1 adding DE instead of a track directly connected to A/B) remains ambiguous. This may depend on additional constraints not observed in this trajectory.

**Evidence:**
- H14-step1: K2 removed CD (direct).
- H14-step3: K2 added BD (disconnected).
- H14-step5: K3 added BE (disconnected).
- H14-step7: K3 removed BC (direct).
- H14-step2 and step8: K1 modified tracks connected to A/B based on relationship.
