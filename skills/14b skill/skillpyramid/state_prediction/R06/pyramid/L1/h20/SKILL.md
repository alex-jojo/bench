---
name: state-prediction-r06-h20
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):** Toggles the presence of the AB track. If AB is absent, it adds it; if present, it removes it. Confirmed in steps 5 and 8 of trajectory H20.
- **K3 (BE):** [reuse skill: button-toggle-be-track | when: K3 pressed | provides: toggle BE track presence]
- **K2 (CD):** Toggles the CD track. Confirmed in step 2 of H20 (CD added) and step 6 (CD removed, though the after state appears inconsistent with this).

**Unresolved Cases:**
- **K2 (CD) in step 1 and step 6:** The data shows DE or BC being added instead of CD, which contradicts the expected behavior. These inconsistencies suggest possible errors in the trajectory data or unaccounted edge cases (e.g., overlapping track interactions).

**Evidence:**
- Steps 5 and 8 of H20 confirm K1 and K3 toggle their respective tracks.
- Step 2 of H20 confirms K2 adds CD when absent.
- Step 3 of H20 confirms K3 removes BE when present.

**Untested Possibilities:**
- Whether K2 can affect tracks other than CD (e.g., DE or BC) in specific states. The trajectory does not provide evidence for this, and the problem states the same button should always affect the same track pair.
