---
name: state-prediction-r01-h02
description: |
  Provisional Skill for Button Actions (with toggle delegation)
---

### Provisional Skill for Button Actions

**Observations from Trajectory H02:**
- **K3 (BE) press** removes **DE** (a track involving E, the second station in BE's pair).
- **K2 (CD) press** removes **AC** (a track involving C, the first station in CD's pair).
- **K1 (AB) press** removes **CD** (a track involving C, the first station in AB's pair) and later adds **AE** (a track involving E, the second station in AB's pair).

**Supported Rules:**
- Pressing a button toggles the direct track between its assigned inspection pair (AB, CD, or BE) using the [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]. This operation ensures the track is added if absent or removed if present.
- The observed effects (e.g., K1 removing CD and adding AE) may reflect indirect consequences of the toggle operation or state-specific interactions not fully captured by the atomic skill.

**Applicability:**
- These patterns are observed in the provided trajectory and are now grounded in the atomic toggle operation. However, the same button may still have different effects depending on the current map state.

**Unresolved Cases:**
- The exact mechanism (e.g., which station in the pair determines the target track) remains uncertain. For example, K1 (AB) removes CD (involving C, the first station in AB's pair) and adds AE (involving E, the second station in AB's pair), suggesting potential state-dependent behavior beyond the atomic toggle.

**Conclusion:**
Pressing a button toggles the direct track between its assigned inspection pair via the [reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]. This operation forms the core mechanism, though additional context-specific rules may influence observed outcomes.

[reuse skill: toggle-inspection-pair-track | when: button press | provides: toggle direct track between inspection pair]
