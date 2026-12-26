---
name: state-prediction-r03-h15
description: |
  Skill: Button Actions Based on Pair State (Delegates to Shared Track Toggle)
---

### Skill: Button Actions Based on Pair State

**Supported Rules:**
- **K1 (AB):** [reuse skill: button-toggle-state-dependent-track | when: button K1 pressed | provides: toggle track related to AB based on pre-press relationship]
- **K2 (CD):** [reuse skill: button-toggle-state-dependent-track | when: button K2 pressed | provides: toggle track related to CD based on pre-press relationship]
- **K3 (BE):** [reuse skill: button-toggle-state-dependent-track | when: button K3 pressed | provides: toggle track related to BE based on pre-press relationship]

**Unresolved Cases:**
- **K2 and K3:** Observed deviations in steps 3 and 5 (K3 adding DE, K2 adding AE) suggest untested scenarios or data inconsistencies. These cases are now governed by the shared toggle logic but may require further validation.
- **K1:** The removal of AB in step 4 conflicts with the goal state requiring AB, indicating potential edge cases not fully covered by the shared mechanism.

**Conclusion:** Button actions now delegate to the shared track toggle mechanism, which dynamically selects tracks based on the pre-press relationship (direct/indirect/disconnected) for their assigned pairs. Exceptions noted in the original skill remain as potential edge cases requiring additional testing.
