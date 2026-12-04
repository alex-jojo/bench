---
name: state-prediction-r11-h18
description: |
  Provisional Skill for Instance H18 with Track Toggle Reuse
---

### Provisional Skill for Instance H18

**Observed Rules:**
- Pressing **K3 (BE)** removes the track **CE** (connected to station E in the inspection pair).
- Pressing **K2 (CD)** removes **AD** (connected to D) and later adds **DE** (connected to D and E).
- Pressing **K1 (AB)** removes **CD** (connected to D).

**Applicability:**
- These effects suggest that pressing a button may affect tracks connected to **one of the stations** in the inspection pair (e.g., D in K2, E in K3). However, this is **not confirmed** by other data, as the same button (K2) toggles different tracks in different states.
- The removal of **BD** in step 3 (pressing K1) contradicts the pattern, as BD is not connected to A or B (the inspection pair for K1).

**Unresolved Cases:**
- **K1 (AB)**: The removal of **CD** (not connected to A or B) is unexplained and may be coincidental or part of a different rule.
- **K2 (CD)**: Its dual effect (removing AD, then adding DE) suggests variable behavior, possibly tied to the presence/absence of other tracks.

**Evidence:**
- Trajectory H18 shows **K3 → remove CE**, **K2 → remove AD**, **K2 → add DE**, and **K1 → remove CD**.
- No other trajectories are provided to validate or refute these patterns.

**Conclusion:**
- **Supported Rule**: Pressing a button may remove or add a track connected to **one station** in the inspection pair (e.g., D for K2, E for K3). However, this is **not universally applicable** and requires further testing.

## Workflow
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track between inspection pair stations]
3. Verify the track state change for the inspection pair's direct connection (AB, CD, or BE).

## Verification
Confirm that the track between the inspection pair's stations has been flipped (removed if present, added if absent) using the shared toggle operation.

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations (AB, CD, or BE) via the shared toggle operation.
- Does not consider indirect connections or other tracks.
- Assumes the same button and relationship always select the same edit.
