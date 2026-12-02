---
name: state-prediction-r01-h19
description: |
  Provisional Skill: Button Press Effects on Track Connectivity (with toggle reuse)
---

### Provisional Skill: Button Press Effects on Track Connectivity

**Observed Rules:**
- **K1 (AB)**, **K2 (CD)**, and **K3 (BE)** all perform a core operation of toggling the direct track between their assigned inspection pair. This operation is now delegated to the shared atomic skill `[reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle]`.
- Edge cases (e.g., K1 affecting AE instead of AB in h03, K2 removing AC in step 1) remain unexplained and require further testing. These effects are not covered by the core toggle operation.

**Unresolved Cases:**
- **K2 (CD)** inconsistently affects tracks like **AC**, **BC**, or **AD** (steps 1, 5, 6), suggesting potential interactions beyond the direct CD toggle.
- The relationship between **K1 (AB)** and unrelated tracks like **AE** or **CD** (step 4) remains unexplained.

**Applicability:**
- The core toggle of the direct inspection pair track (AB, CD, BE) is fully handled by `[reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle]`.
- Other effects (e.g., indirect removals or unrelated track modifications) require further investigation.

**Evidence:**
- **H19** step 1: K2 (CD) removed **CD** (direct) → confirmed via toggle.
- **H19** step 3: K3 (BE) removed **DE** (indirect) → confirmed via toggle.
- **H19** step 4: K1 (AB) removed **CD** (indirect) → untested effect outside toggle scope.

## Workflow
1. Identify the pressed button (K1, K2, K3) and its assigned inspection pair (AB, CD, BE).
2. [reuse skill: toggle-inspection-pair-track | when: button press | provides: direct track toggle]
3. Observe any secondary effects (e.g., unrelated track removals) and log for further analysis.

## Verification
- Confirm the direct track between the inspection pair is toggled (added/removed) via the shared skill.
- Note any unexpected changes to unrelated tracks for debugging.

## Constraints / Guardrails
- This skill assumes the shared toggle operation is accurate for direct inspection pair tracks.
- Unexplained secondary effects (e.g., K2 removing AC) are not covered by the core toggle and require separate investigation.
