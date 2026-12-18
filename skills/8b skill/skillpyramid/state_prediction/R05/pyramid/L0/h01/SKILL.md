---
name: state-prediction-r05-h01
description: |
  Skill: Button Toggle Rule for Inspection Pairs
---

### Skill: Button Toggle Rule for Inspection Pairs

**Rules:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Pre-Press Relationship Classification:**  
- **Direct:** If the inspection pair’s track exists in the current map.  
- **Disconnected:** If the inspection pair’s track does not exist and no alternate route connects the stations.  

**Applicability:**  
This rule applies to all button presses in the same instance. The toggle action (add/remove) depends on the track’s presence before the press.  

**Unresolved Cases:**  
- **Indirect Connections:** If the inspection pair’s track is absent but other tracks create an indirect route, the relationship is **indirect**. However, the trajectory does not provide evidence of such cases.  
- **Ambiguity in Trajectory Steps:** The provided trajectory shows conflicting outcomes (e.g., K1 removing AB when absent), which may indicate errors or untested edge cases.  

**Evidence from Trajectory H01:**  
- **K2 (CD):** Removed CD in step 1 (pre-press: direct), added CD in step 3 (pre-press: disconnected).  
- **K1 (AB):** Removed AB in step 2 (pre-press: disconnected), added AB in step 5 (pre-press: direct).  
- **K3 (BE):** Added BE in step 4 (pre-press: disconnected).  

**Conclusion:**  
The toggle rule is consistent with the trajectory, but indirect relationships remain untested. The skill assumes the inspection pair’s track is directly connected or disconnected, with indirect routes requiring further analysis.
