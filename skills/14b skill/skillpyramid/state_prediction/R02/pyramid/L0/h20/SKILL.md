---
name: state-prediction-r02-h20
description: |
  Provisional Skill for Instance H20
---

### Provisional Skill for Instance H20

**Supported Rules:**
- Pressing a button toggles the track between the assigned pair (from `inspection_pairs`). If the track exists, it is removed; if not, it is added. This applies to:
  - **K1 (AB)**: Toggles AB track (steps 3 and 4).
  - **K3 (BE)**: Toggles BE track (steps 1 and 5).
  - **K2 (CD)**: Toggles CD track (step 6).

**Applicability:**
- When the assigned pair’s track is **not present**, pressing the button **adds** it (e.g., K1 in step 3 adds AB, K3 in step 1 adds BE).
- When the assigned pair’s track is **present**, pressing the button **removes** it (e.g., K2 in step 6 removes CD).

**Unresolved Cases:**
- **Step 2 (K2 pressed)**: The assigned pair is CD, but the after-state removes AD (not CD). This contradicts the rule, as CD was not present before the press, so it should have been added. This inconsistency suggests either an error in the data or an untested possibility that the button may affect other tracks under specific conditions.
- **Step 4 (K1 pressed)**: AB is present, but pressing K1 adds CD instead of removing AB. This violates the expected toggle behavior for K1, indicating an untested scenario where the button might interact with other tracks or the rule is not universally applicable.

**Conclusion:**
- The skill is **supported** for K1 and K3, where the button toggles the assigned pair’s track. For K2, the rule holds in step 6 but fails in step 2, leaving this case unresolved. Future tasks should verify whether K2’s behavior in step 2 is due to an error or an untested exception.
