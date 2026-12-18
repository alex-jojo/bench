---
name: state-prediction-r12-h06
description: |
  Skill: Button Press Effects and Relationship Classification
---

### Skill: Button Press Effects and Relationship Classification

**Supported Rules:**
- **Button Action:** Pressing a button toggles the presence of the track between the stations in its inspection pair. For example, pressing **K1** (AB) adds/removes the AB track.
- **Pre-Press Relationship Classification:**
  - **Direct:** The inspection pair's track is present.
  - **Indirect:** The inspection pair's track is absent, but there exists a path through other tracks.
  - **Disconnected:** No path exists between the inspection pair's stations.

**Applicability:**
- The classification depends on the current map state. For instance:
  - **K2 (CD)** in the initial state is **disconnected** (no CD track and no path between C/D).
  - **K3 (BE)** in step 2 is **direct** (BE track exists).
  - **K3 (BE)** in step 5 is **indirect** (BE track absent, but B/C/E form a path).
  - **K2 (CD)** in step 7 is **disconnected** (CD absent and no path).

**Unresolved Cases:**
- If the inspection pair's track is absent and no path exists (e.g., **K2 (CD)** in the initial state), the edit adds the track, transitioning from **disconnected** to **direct**. This case is resolved by the button's toggle effect.

**Evidence from Trajectory H06:**
- **Step 1 (K2):** CD is **disconnected** → added (direct).
- **Step 2 (K3):** BE is **direct** → removed (indirect).
- **Step 5 (K3):** BE is **indirect** → added (direct).
- **Step 7 (K2):** CD is **disconnected** → added (direct).

This skill demonstrates how button presses toggle tracks and how the pre-press relationship (direct, indirect, disconnected) influences the outcome.
