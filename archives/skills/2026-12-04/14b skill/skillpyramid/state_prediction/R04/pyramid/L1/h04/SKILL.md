---
name: state-prediction-r04-h04
description: |
  Provisional Skill for Instance H04 with Track Toggle Reuse
---

### Provisional Skill for Instance H04

**Supported Rules:**
- **K1 (AB):** Pressing K1 toggles the track between A and B.  
  - *Evidence:* In step 5, pressing K1 (when AB was not present) added AB. In step 7, pressing K1 (when AB was present) removed it (though the after state shows AB still present, this may reflect an inconsistency or unobserved edge case).
- **K2 (CD):** Pressing K2 toggles the track between C and D.  
  - *Evidence:* In step 4, pressing K2 (when CD was not present) added CD. In step 1, pressing K2 (when CD was not present) failed to add CD (conflict; see below).
- **K3 (BE):** Pressing K3 toggles the track between B and E.  
  - *Evidence:* In step 6, pressing K3 (when BE was not present) failed to add BE instead adding AC (conflict; see below).

**Unresolved Cases:**
- **Step 1 (K2):** Pressing K2 (CD) when CD was absent removed BD instead of adding CD. This contradicts the expected toggle behavior for CD and suggests either an error in the trajectory or an untested rule (e.g., button press affects a different track under specific conditions).
- **Step 2 (K3):** Pressing K3 (BE) when BE was absent added DE instead of BE. This indicates a deviation from the expected toggle behavior for BE.
- **Step 3 (K1):** Pressing K1 (AB) when AB was absent removed AD instead of adding AB. This further suggests inconsistencies in the observed effects.

**Applicability:**
- The rules for K1 and K2 are supported by at least one consistent observation (steps 5 and 4, respectively). K3 lacks consistent evidence due to conflicting results.
- The skill assumes that button presses toggle the track for the assigned pair unless contradicted by explicit evidence (e.g., steps 1, 2, 3, 6, 7).

**Untested Possibilities:**
- The button press may affect other tracks under specific conditions (e.g., if the pair’s track is already present or if other tracks exist).
- The trajectory may contain errors or edge cases not covered by the observed steps.

**Workflow Update:**
[reuse skill: track-toggle-inspection-pair | when: button press (K1/K2/K3) | provides: toggle inspection pair track based on pre-press relationship]

**Conclusion:**
The core toggle behavior for K1, K2, and K3 is now delegated to the `track-toggle-inspection-pair` skill, which evaluates the pre-press relationship (direct/indirect/disconnected) to determine the track modification. However, some steps contradict this, indicating unresolved variability or data inconsistencies. Further testing is needed to confirm these rules.
