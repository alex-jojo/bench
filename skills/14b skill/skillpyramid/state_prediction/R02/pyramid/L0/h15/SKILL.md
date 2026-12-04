---
name: state-prediction-r02-h15
description: |
  Skill: Button Press Effects on Track Pairs
---

### Skill: Button Press Effects on Track Pairs

**Observed Rules:**
- **K1 (AB):** Toggles the presence of the AB track. If AB is present, it is removed; if absent, it is added.
- **K2 (CD):** Toggles the presence of the CD track. If CD is present, it is removed; if absent, it is added.
- **K3 (BE):** Toggles the presence of the BE track. If BE is present, it is removed; if absent, it is added.

**Applicability:**
- These rules are derived from steps where the button press directly affects the assigned pair (e.g., Step 4: K1 removes AB when present; Step 2: K2 removes CD when present; Step 3: K3 adds BE when absent).
- Conflicts in other steps (e.g., Step 1: K1 removes CE instead of toggling AB) suggest potential data inconsistencies or untested edge cases.

**Unresolved Cases:**
- **Step 1 (H15):** Pressing K1 removes CE, which is not the assigned pair AB. This contradicts the observed rules and may indicate an untested scenario or data error.
- **Step 6 (H15):** Pressing K2 results in adding BC instead of toggling CD. This suggests an untested possibility or an alternative rule not yet confirmed.

**Conclusion:**
The skill supports toggling the assigned track pair (AB, CD, BE) based on its presence. However, discrepancies in certain steps highlight the need for further validation. Trajectory H15 confirms K1, K2, and K3 toggle their respective pairs in most cases, but anomalies like Step 1 and Step 6 remain unresolved.
