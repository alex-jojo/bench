---
name: state-prediction-r07-h12
description: |
  Skill: Button Effects on Track Map
---

### Skill: Button Effects on Track Map

**Supported Rules:**
- **K3 (BE):** When the stations BE are **disconnected**, pressing K3 **adds a track between BE**. This is confirmed in step 3 of trajectory H12, where BE was absent before the press and was added afterward.
- **K2 (CD):** When the stations CD are **directly connected**, pressing K2 **removes the CD track**. This is evident in step 4 of H12, where CD was present before the press and was removed afterward.
- **K1 (AB):** Pressing K1 **toggles the AB track** (adds if absent, removes if present). This is observed in step 6 of H12, where AB was removed after being present in earlier steps. However, step 2 and step 7 show inconsistent effects (adding CE and AC), which may indicate additional or conditional rules not yet tested.

**Unresolved Cases:**
- **K1 (AB):** The addition of CE (step 2) and AC (step 7) during K1 presses suggests that K1 may affect other tracks under specific conditions, but these effects are not fully explained by the current data. Further testing is needed to determine if these are edge cases or part of a broader rule.
- **K3 (BE):** The addition of DE in step 1 (H12) contradicts the expected effect of toggling BE. This may indicate a data anomaly or an untested rule where K3 affects other tracks under certain conditions.

**Applicability:**
- Rules for K3 and K2 are well-supported by the trajectory data.
- K1's behavior requires further investigation to clarify its full effect.
