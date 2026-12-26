---
name: state-prediction-r07-h05
description: |
  Skill Output
---

### Skill Output

**Rules Established:**
- Pressing **K3 (BE)** toggles the presence of the track between stations **B** and **E**. 
  - In the second step, pressing K3 adds **BE** (before: no BE; after: BE present).
  - In the third step, pressing K3 removes **BE** (before: BE present; after: BE absent).
- Pressing **K1 (AB)** and **K2 (CD)** does not alter the track between their respective pairs in the observed steps. However, the first step's addition of **CE** (not part of any inspection pair) suggests an untested possibility that the button press may have an unintended effect, though this is not consistent with the inspection_pairs mapping.

**Unresolved Cases:**
- The first step's addition of **CE** (not in inspection_pairs) is unexplained and may indicate a system error or an untested edge case. The inspection_pairs only map K1: AB, K2: CD, K3: BE, so CE's addition is inconsistent with the provided logic.

**Evidence:**
- Trajectory H05: Pressing K3 toggles BE. Pressing K1 and K2 does not change their respective tracks in the observed steps. The CE addition in step 1 is unexplained and not aligned with the inspection_pairs.

**Conclusion:**
The button press for **K3** reliably toggles the track between **B** and **E**. Pressing **K1** and **K2** does not alter their respective tracks in the observed steps, but the addition of **CE** in step 1 remains untested and inconsistent with the provided inspection_pairs. The skill is constrained by the given mapping, and the CE addition is an unresolved anomaly.

--- SKILL 2 ---
name: track-toggle-between-pairs
description: Toggles the presence of a track between two stations in the inspection pair based on the current state of the track map.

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
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: button press executed | provides: toggled track state]
3. Update the track map with the toggled track.

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect is consistent with the inspection pair's mapping, even if other tracks are modified in some states.

## Constraints / Guardrails
- The button press's effect is context-sensitive and depends on the current state of the track map.
- The inspection pairs (AB, CD, BE) are the primary targets of the button press, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled track between the inspection pair's stations.
