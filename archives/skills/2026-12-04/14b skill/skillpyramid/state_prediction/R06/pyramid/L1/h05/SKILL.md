---
name: state-prediction-r06-h05
description: |
  Skill for Button Actions in Trajectory H05 with BE Track Toggle Reuse
---

### Skill for Button Actions in Trajectory H05

**Observed Rules:**
- **K1 (AB)** toggles the track **CD** (not its assigned pair AB). Pressing K1 adds CD when absent.
- **K2 (CD)** toggles tracks **DE** and **BC** (not its assigned pair CD). Pressing K2 adds DE and BC when absent.
- **K3 (BE)**: [reuse skill: button-toggle-be-track | when: K3 pressed | provides: toggle BE track]

**Applicability:**
- These rules are derived from the changes in the track map during the trajectory. For example:
  - In step 2, pressing K1 (AB) added **CD**.
  - In step 1 and 3, pressing K2 (CD) added **DE** and **BC**, respectively.
  - In step 4, pressing K3 (BE) triggers the BE track toggle via the reused skill.

**Unresolved Cases:**
- The mismatch between button pairs (e.g., K1 toggling CD) and their inspection_pairs (AB) remains unexplained. The evidence does not confirm whether the button actions are misaligned with their assigned pairs or if the inspection_pairs mapping is incorrect.

**Evidence:**
- **Trajectory H05** confirms that K3 consistently triggers the BE track toggle (via the reused skill), while K1 and K2 add tracks unrelated to their inspection_pairs. This suggests a possible error in the inspection_pairs mapping or an untested behavior in K1/K2.
