---
name: state-prediction-r01-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
The button `K3` (BE) when the inspection pair is **indirect** (pre-press: B and E connected via C-D) removes a track in the path (e.g., DE), disconnecting B and E. The button `K2` (CD) when the inspection pair is **direct** (pre-press: CD present) removes the track CD, but this action is inconsistent with the trajectory's after-state (CD remains). The button `K1` (AB) when the inspection pair is **disconnected** (pre-press: A and B not connected) adds a track (e.g., AE) to connect A and E.  

**Rules Supported:**  
- **Indirect Relationship (BE):** Remove a track in the path between the stations (e.g., DE).  
- **Direct Relationship (CD):** Remove the track between the stations (CD).  
- **Disconnected Relationship (AB):** Add a track to connect the stations (e.g., AE).  

**Unresolved Cases:**  
- The action for `K2` (CD) when direct does not align with the trajectory (CD remains in the after-state).  
- The rule for `K1` (AB) when disconnected adds AE, which is not the direct track (AB), suggesting an alternative edit.  

**Trajectory Evidence:**  
- **H02 Step 1:** Pressing K3 (BE) with indirect relationship removes DE.  
- **H02 Step 2:** Pressing K2 (CD) with direct relationship fails to remove CD.  
- **H02 Step 3:** Pressing K1 (AB) with disconnected relationship adds AE.  

**Conclusion:**  
The button actions are consistent with removing path tracks for indirect relationships and adding tracks for disconnected ones, but the direct relationship rule for K2 is inconsistent with the trajectory.
