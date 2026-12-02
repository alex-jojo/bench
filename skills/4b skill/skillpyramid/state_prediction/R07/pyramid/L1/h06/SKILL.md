---
name: state-prediction-r07-h06
description: |
  **Skill Output:**
---

**Skill Output:**  
The button presses toggle tracks between the stations in their respective inspection pairs:  
- **K1 (AB):** Toggles the presence of track AB.  
- **K2 (CD):** Toggles the presence of track CD.  
- **K3 (BE):** Toggles the presence of track BE.  

**Supported Rules:**  
1. **Button Action Consistency:** Pressing a button (K1, K2, K3) toggles the track between the two stations in its inspection pair. This is confirmed in steps 2–5, where K3 (BE) adds/removes BE, K2 (CD) removes CD, and K1 (AB) removes AB.  
2. **Track Toggling:** The same button press consistently adds/removes the track between its inspection pair stations, regardless of prior state.  

**Unresolved Cases:**  
- **Step 1 (K1):** The after state includes CE, which is not in the inspection pair AB. This contradicts the rule that K1 toggles AB. This could indicate an error in the trajectory or an untested possibility that K1 affects other tracks (e.g., AC) in this context.  
- **Disconnection/Indirect Connections:** The inspection pairs (AB, CD, BE) are not always directly connected. For example, BE (K3) is a direct track, but BE might be part of an indirect route in other states.  

**Evidence:**  
- Trajectory H06 confirms that K3 (BE) adds/removes BE (steps 2–3), K2 (CD) removes CD (step 4), and K1 (AB) removes AB (step 5).  
- The inconsistent addition of CE in step 1 (K1) suggests an untested possibility that K1 may affect unrelated tracks in specific states.  

**Conclusion:**  
The button presses consistently toggle tracks between their inspection pairs, but step 1’s anomaly highlights a potential edge case where the same button might affect unrelated tracks. Further data is needed to resolve this.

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
2. [reuse skill: track-toggle-between-pairs | when: K1 | provides: toggle AB track]
3. [reuse skill: track-toggle-between-pairs | when: K2 | provides: toggle CD track]
4. [reuse skill: track-toggle-between-pairs | when: K3 | provides: toggle BE track]
5. Update the track map with the toggled track.

## Verification
- Confirm that the track between the inspection pair's stations is either added or removed based on its presence in the track map before the press.
- Ensure that the button press's effect is consistent with the inspection pair's mapping, even if other tracks are modified in some states.

## Constraints / Guardrails
- The button press's effect is context-sensitive and depends on the current state of the track map.
- The inspection pairs (AB, CD, BE) are the primary targets of the button press, though anomalies (e.g., modifying unrelated tracks) may occur in some states.
- The skill assumes consistency in the button's effect unless contradicted by evidence.

## Output
- A track map updated with the toggled track between the inspection pair's stations.
