---
name: state-prediction-r06-h16
description: |
  Skill: Button Action Toggle for Inspection Pairs with Connectivity Check
---

### Skill: Button Action Toggle for Inspection Pairs

**Supported Rules:**
- **K1 (AB):** Toggles the track between A and B. If absent, adds it; if present, removes it.
- **K2 (CD):** Toggles the track between C and D. If absent, adds it; if present, removes it.
- **K3 (BE):** Toggles the track between B and E. If absent, adds it; if present, removes it.

**Applicability:**
- Each button press toggles the specific track between the inspection pair stations. The same button always toggles the same track, regardless of the map state.
- The effect of a button press depends on the current presence of the track. If the track exists, pressing the button removes it; if not, it adds it.

**Workflow:**
1. **Pre-Press Check:** [reuse skill: track-presence-connectivity-check | when: pre-press inspection | provides: relationship classification] to determine the current relationship (direct, indirect, disconnected) between the inspection pair stations.
2. **Apply Toggle:** Toggle the specific track for the inspection pair based on its current presence state.

**Unresolved Cases:**
- **Discrepancy in Trajectory:** In the first step of the trajectory, pressing **K3 (BE)** removes the track **BE** from the map, but **BE** was not present initially. This contradicts the expected behavior of toggling (adding if absent). This suggests either an error in the trajectory or an unobserved rule (e.g., the button might remove the track regardless of its presence, or the track was implicitly present in an unrecorded state).

**Observations:**
- **K3 (BE) in Initial State:** Before the first press, the track **BE** is absent. The classification is **disconnected** (no direct or indirect route between B and E).
- **K1 (AB) in Step 2:** After pressing **K1**, the track **AB** is added, connecting A to B. This confirms the toggle rule.
- **K2 (CD) in Step 3:** The track **CD** remains present after pressing **K2**, implying the toggle rule may have failed or the track was already present.

**Conclusion:**
The skill assumes the toggle rule applies consistently, but the first step of the trajectory introduces an unresolved contradiction. Future tasks should validate the toggle behavior for all buttons under varying map states.
