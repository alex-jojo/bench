---
name: state-prediction-r07-h08
description: |
  **Skill Output:**
---

The button press for `K3` (BE) adds or removes a track between stations B and E, but its effect depends on the current track map. Before the first press, stations B and E are **disconnected** (no direct or indirect track). After adding DE in the first step, B and E become **indirectly connected** via D. This demonstrates that the same button can yield different classifications (direct/indirect/disconnected) based on the map state.  

**Rules Supported:**  
- **Button Effect Variability:** The same button (e.g., K3) can add/remove tracks between its assigned pair (BE) depending on the current map state.  
- **Classification Dependency:** The classification of a pair (BE) is determined by the track map before the press.  

**Unresolved Cases:**  
- The first step’s addition of DE (not BE) when pressing K3 suggests the button may affect unrelated tracks in some states, though this contradicts the inspection_pairs. This could indicate an error in the trajectory data or a non-standard button behavior.  

**Evidence:**  
- Trajectory H08: Step 1 (before: AB, AD, BD, CD) → K3 adds DE (disconnected BE).  
- Step 2 (before: AB, AD, BD, CD, DE) → K3 adds BE (indirectly connected BE).  

**Conclusion:**  
The button’s effect is state-dependent. The classification of the pair (BE) is determined by the map’s connectivity before the press. Future presses must evaluate the current track map to determine the pair’s classification.

# Track Toggle Between Pairs

## Purpose
Toggles the presence of a track between two stations in the inspection pair (AB, CD, BE) based on the current state of the track map.

## When to Use
- When a button press (K1, K2, K3) is executed.
- When the inspection pair's track needs to be added or removed based on its current state.

## Inputs / Expected Context
- The current track map state (which tracks are present).
- The inspection pair associated with the button press (AB, CD, BE).

## Workflow
[reuse skill: track-toggle-between-pairs | when: When a button press (K1, K2, K3) is executed. | provides: Toggles the presence of a track between the inspection pair's stations based on the current track map state.]

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect is consistent with the inspection pair's mapping, even if other tracks are modified in some states.

## Constraints / Guardrails
- The button press's effect is context-sensitive and depends on the current state of the track map.
- The inspection pairs (AB, CD, BE) are the primary targets of the button press, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled track between the inspection pair's stations.
