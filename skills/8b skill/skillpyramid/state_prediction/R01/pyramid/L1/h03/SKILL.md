---
name: state-prediction-r01-h03
description: |
  Applies inspection pair toggle rules while delegating relationship classification to a reusable skill
---

### Skill Output

**Supported Rules:**
- **K1 (AB):** Toggles the track between A and B.  
  - **Pre-press relationship:** Indirect (A and B are connected via C).  
  - **Post-press effect:** Direct (if AB is added) or disconnected (if removed).  
- **K2 (CD):** Toggles the track between C and D.  
  - **Pre-press relationship:** Direct (CD is present in the initial map).  
  - **Post-press effect:** Removes CD (as seen in the first step's transition from `["AC","BC","BD","CD"]` to `["BC","BD","CD"]`).  
- **K3 (BE):** Toggles the track between B and E.  
  - **Pre-press relationship:** Disconnected (BE is absent in the initial map).  
  - **Post-press effect:** Adds BE (as seen in step 3, where BE is introduced).  

**Observations from Trajectory (H03):**
- **K2 (CD):** In the first step, CD is removed, confirming the rule that K2 toggles CD.  
- **K1 (AB):** In the second step, AB is added, transitioning from an indirect (via C) to a direct connection between A and B.  
- **K3 (BE):** In the third step, BE is added, transitioning from disconnected to direct.  
- **K1 (AB):** In the fourth step, AB is removed, reverting to an indirect connection between A and B.  

**Unresolved Cases:**
- **K2 (CD) in Step 1:** The after list includes CD, which contradicts the expected removal. This may indicate an error in the data or an untested edge case where the toggle operation is misapplied.  
- **AE Addition:** The goal includes AE, but no button press explicitly toggles AE. This suggests the possibility of an unaccounted track addition, though the rules specify edits are limited to inspection pairs.  

**Conclusion:**  
The rules are consistent with the trajectory's observed transitions, except for potential discrepancies in CD toggling and AE's origin. The skill supports applying the inspection pair's toggle rule while noting unresolved ambiguities in edge cases.

[reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press relationships | provides: direct/indirect/disconnected classification]

**Workflow**  
1. **Evaluate Pre-Press Relationship**:  
   - Use [reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press relationships | provides: direct/indirect/disconnected classification] to determine the current relationship between the inspection pair.  
2. **Apply Toggle Action**:  
   - Based on the inspection pair's button (K1/K2/K3), add or remove the corresponding track.  
   - Update the track configuration and reclassify connectivity for affected stations.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data (e.g., no BFS/DFS logic).  
- Assumes tracks are undirected (AB = BA).  
- Depends on track-presence-and-connectivity-checker for accurate pre-press relationship classification.  

**Output**  
- Updated track configuration after applying the toggle action.  
- Post-press relationship classification for the inspection pair.
