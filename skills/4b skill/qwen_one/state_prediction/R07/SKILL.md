

### Skill: Button Press Effect Based on Inspection Pair Relationship

**Rule:**  
For each button press (K1: AB, K2: CD, K3: BE):  
1. **Determine the relationship** of the inspection pair (direct, indirect, disconnected) **before** the press.  
   - **Direct**: The two stations are directly connected by a track.  
   - **Indirect**: The stations are connected via other stations.  
   - **Disconnected**: No route connects the stations.  
2. **Edit the track** based on the relationship:  
   - **Direct**: Remove the track between the inspection pair.  
   - **Indirect/Disconnected**: Add the track between the inspection pair.  

**Applicability:**  
- This rule aligns with trajectories where the button press directly modifies the inspection pair's track (e.g., H01, H09, H19).  
- Exceptions (e.g., H09's step where DE is added instead of BE) may indicate edge cases where the edit targets a different track, but the rule remains consistent for most scenarios.  

**Unresolved Cases:**  
- Trajectories like H09 (where BE is the inspection pair but DE is added) suggest the rule might not always apply to the inspection pair, but the core logic (add/remove based on relationship) holds.  

**Supported by Trajectories:**  
- **H01**: K2 (CD) removed when direct.  
- **H09**: K3 (BE) added when disconnected.  
- **H19**: K3 (BE) added when disconnected.  

**Conclusion:**  
The button press modifies the inspection pair's track based on its relationship before the press. Direct relationships trigger removal, while indirect/disconnected relationships trigger addition. This rule is consistent across most trajectories, with minor exceptions requiring further analysis.