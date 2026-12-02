---
name: state-prediction-r07-h15
description: |
  When to use state-prediction-r07-h15.
---

### Skill Output

**Rules Established:**
- Pressing a button (K1, K2, K3) toggles the presence of the track between the two stations in the inspection pair. If the track is present, it is removed; if absent, it is added.
- The same button and relationship (inspection pair) always produce the same edit (add/remove) in any state.

**Applicability:**
- **K1 (AB):** Before any press, stations A and B are **disconnected** (no direct track). Pressing K1 adds the track AB if absent or removes it if present.
- **K2 (CD):** Before any press, stations C and D are **disconnected** (no direct track). Pressing K2 adds the track CD if absent or removes it if present.
- **K3 (BE):** Before any press, stations B and E are **disconnected** (no direct track). Pressing K3 adds the track BE if absent or removes it if present.

**Unresolved Cases:**
- The first step shows pressing K2 (CD) removes CD, but CD was not present. This suggests the button may remove the track regardless of its presence, which contradicts the rule of toggling. However, this is an untested possibility, as the evidence only shows the effect of the button in specific states.
- The third step shows pressing K3 (BE) adds BE, but the after state also includes DE, which is not in the inspection pair. This implies the button may have an effect beyond the inspection pair, but this is not ruled out by the evidence.

**Evidence:**
- Trajectory H15 confirms that pressing K2 (CD) removes CD in the first step, even though it was not present. This suggests the button may always remove the track, though this is not confirmed by the evidence.
- The final reward of 0 indicates the goal was not reached within the budget, but individual steps may have correct effects (e.g., adding BE in the third step).

**Conclusion:**
The inspection pairs are **disconnected** in all initial states. Pressing a button toggles the track between the inspection pair's stations. However, the first step's inconsistency (removing CD when it was not present) suggests an untested possibility that the button may always remove the track, though this is not confirmed by the evidence.

# state-prediction-r07-h15

## Purpose
Predict the track map after a button press by toggling the inspection pair's track based on the current state.

## When to Use
- When analyzing the effect of a button press (K1, K2, K3) on the track map.
- When determining the relationship (direct, indirect, disconnected) between stations in the inspection pair.

## Inputs / Expected Context
- The current track map state (which tracks are present).
- The inspection pair associated with the button press (AB, CD, BE).

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: button press (K1, K2, K3) | provides: toggle track between inspection pair stations]
3. Verify the updated track map reflects the toggled state of the inspection pair's track.

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect is consistent with the inspection pair's mapping, even if other tracks are modified in some states.

## Constraints / Guardrails
- The button press's effect is context-sensitive and depends on the current state of the track map.
- The inspection pairs (AB, CD, BE) are the primary targets of the button press, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled track between the inspection pair's stations.
