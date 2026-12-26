---
name: state-prediction-r05-h12
description: |
  Provisional Skill for Instance with Shared Track Toggle Logic
---

### Provisional Skill for Instance

**Supported Rules:**
- **K1 (AB):** Pressing K1 delegates to [reuse skill: toggle-inspection-pair-track | when: AB inspection pair | provides: track toggle based on relationship state]
- **K3 (BE):** Pressing K3 delegates to [reuse skill: toggle-inspection-pair-track | when: BE inspection pair | provides: track toggle based on relationship state]
- **K2 (CD):** Pressing K2 delegates to [reuse skill: toggle-inspection-pair-track | when: CD inspection pair | provides: track toggle based on relationship state]

**Unresolved Cases:**
- **K2 (CD):** Historical observations show inconsistent outcomes (e.g., removing AE in step 1, adding BC in step 7) that may not align with the CD inspection pair. The toggle logic assumes proper inspection pair alignment, which requires validation.

**Applicability:**
- Rules for K1, K2, and K3 are governed by the shared toggle logic, which handles track modification based on relationship state. K2's applicability depends on resolving its inspection pair alignment issues.

**Evidence:**
- Trajectory H12, steps 3–7, demonstrates K1 and K3 behavior consistent with toggle logic. K2's historical behavior (steps 1 and 7) requires further validation against the shared capability.

## Constraints / Guardrails
- This skill assumes the inspection pair is correctly mapped to the button
- Does not handle edge cases where button presses affect unrelated tracks
- Does not resolve ambiguities in indirect relationship handling (add direct track vs. modify intermediate path)
- K2 (CD) requires validation for alignment with inspection pair logic due to historical inconsistencies
