---
name: state-prediction-r07-h01
description: |
  When to use state-prediction-r07-h01.
---

### Skill Output

**Supported Rules:**
- **Button Action Mapping:** Each button press (K1, K2, K3) toggles the presence of the track between the two stations in the inspection pair. If the track exists, it is removed; if not, it is added.
- **State-Dependent Effects:** The same button press may have different effects depending on the current state of the track map. For example, pressing K2 (CD) removes CD in some states and adds BE in others, indicating the button's effect is context-sensitive.

**Applicability:**
- **K1 (AB):** Toggles the track AB. In the trajectory, pressing K1 removes AB (if present) or adds it (if not). However, in step 2, pressing K1 (AB) removes BD, which contradicts the rule, suggesting the button may also affect unrelated tracks in certain states.
- **K2 (CD):** Toggles the track CD. In step 1, it removes CD; in step 6, it adds BE (which is the inspection pair for K3), indicating the button's effect is not strictly confined to its inspection pair.
- **K3 (BE):** Toggles the track BE. In step 3, it adds DE (not BE), and in step 6, it adds BE, showing the button may affect unrelated tracks in some states.

**Unresolved Cases:**
- **Button K1 (AB):** The trajectory shows pressing K1 removes BD in step 2, which is unrelated to AB. This suggests the button may have additional effects not tied to its inspection pair, or the inspection_pairs may not directly map to the tracks being modified.
- **Button K2 (CD):** The effect of pressing K2 varies between removing CD and adding BE, indicating the button's action is not strictly confined to its inspection pair.

**Evidence from Trajectory H01:**
- **Step 1:** Pressing K2 (CD) removes CD.
- **Step 2:** Pressing K1 (AB) removes BD (unrelated to AB).
- **Step 3:** Pressing K3 (BE) adds DE (unrelated to BE).
- **Step 4:** Pressing K1 (AB) adds AC (unrelated to AB).
- **Step 5:** Pressing K2 (CD) removes AD (unrelated to CD).
- **Step 6:** Pressing K2 (CD) adds BE (related to K3).

**Conclusion:**
The button presses toggle tracks between the inspection pair stations, but the effects are context-dependent and may include unrelated tracks in certain states. The inspection_pairs provide the associated stations, but the actual track modifications are not strictly confined to the inspection pair in all cases. This ambiguity requires further clarification to determine the exact mechanism of the button's effect.

# state-prediction-r07-h01

## Purpose
Predict the track map after a button press by applying the track toggle mechanism for inspection pairs (AB, CD, BE), while accounting for context-dependent anomalies.

## When to Use
- When analyzing button press effects on track maps with inspection pairs (AB, CD, BE).
- When resolving discrepancies between expected and actual track modifications.

## Inputs / Expected Context
- The current track map state (which tracks are present).
- The inspection pair associated with the button press (AB, CD, BE).
- Trajectory data showing button press outcomes.

## Workflow
1. Identify the inspection pair associated with the button press (e.g., K1: AB, K2: CD, K3: BE).
2. [reuse skill: track-toggle-between-pairs | when: inspection pair is pressed | provides: toggles track between pair stations]
3. Analyze the trajectory data to detect anomalies (e.g., unrelated track modifications).
4. Adjust predictions based on observed inconsistencies between expected and actual outcomes.

## Verification
- Confirm that the track between the inspection pair's stations is toggled as per the track-toggle skill.
- Validate that anomalies (e.g., modifying unrelated tracks) are flagged and accounted for in predictions.

## Constraints / Guardrails
- The track-toggle skill handles core toggling logic for inspection pairs.
- Anomalies (e.g., modifying unrelated tracks) are considered context-sensitive and not part of the core mechanism.
- The skill assumes consistency in the track-toggle behavior unless evidence of anomalies is present.

## Output
- A predicted track map after the button press, incorporating both the core toggling mechanism and observed anomalies.
