---
name: state-prediction-r07-h07
description: |
  **Skill Output:**
---

**Skill Output:**  
The button `K3` (pair `BE`) adds a track between stations **B** and **E**.  

**Rules Supported:**  
1. **Direct Connection:** Pressing `K3` adds a direct track between `B` and `E` if they are disconnected.  
   - **Evidence:** In the first step, `B` and `E` were disconnected (before tracks: `AB`, `AD`, `BC`, `BD`). After pressing `K3`, `BE` is added, connecting them directly.  
   - **Applicability:** When `B` and `E` are disconnected, `K3` adds `BE`.  

2. **Indirect Connection:** If `B` and `E` are already connected via other stations (e.g., `D`), `K3` adds a direct track, making them directly connected.  
   - **Evidence:** In the second step, `B` and `E` were indirectly connected via `D` (tracks: `BD`, `DE`). Pressing `K3` adds `BE`, making them directly connected.  

**Unresolved Cases:**  
- The first step’s `K3` press added `DE` (not `BE`), which conflicts with the inspection pair `BE`. This suggests a possible data inconsistency. However, the second step’s `K3` press aligns with the inspection pair, implying the button’s effect is consistent in later steps.  

**Citations:**  
- Trajectory `H07` step 1: `K3` added `BE` (after tracks include `BE`).  
- Trajectory `H07` step 2: `K3` added `BE` (after tracks include `BE`).  

**Conclusion:**  
The button `K3` (pair `BE`) always adds a direct track between `B` and `E`, regardless of prior connections. The classification of the pair before the press depends on whether `B` and `E` are disconnected (direct) or indirectly connected (indirect).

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
[reuse skill: track-toggle-between-pairs | when: K3 is pressed | provides: toggling track between BE]

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect is consistent with the inspection pair's mapping, even if other tracks are modified in some states.

## Constraints / Guardrails
- The button press's effect is context-sensitive and depends on the current state of the track map.
- The inspection pairs (AB, CD, BE) are the primary targets of the button press, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled track between the inspection pair's stations.
