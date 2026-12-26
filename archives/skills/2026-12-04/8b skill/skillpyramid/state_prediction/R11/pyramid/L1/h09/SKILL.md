---
name: track-relationship-classification
description: |
  Classifies track relationships as direct, indirect, or disconnected based on current map state
---

### Skill: Track Relationship Classification Based on Presence and Connectivity

**Rules:**  
1. **Direct**: If the track between the pair exists in the current map.  
2. **Indirect**: If the track does not exist, but the stations are connected through other tracks.  
3. **Disconnected**: If the track does not exist and no path exists through other tracks.  

**Applicability:**  
- Applies to any button press in the instance, using the inspection_pairs.  
- Requires analyzing the current map's track set to determine connectivity.  

**Unresolved Cases:**  
- If the map's connectivity is ambiguous (e.g., multiple paths or overlapping routes), the classification may depend on specific track configurations.  
- The presence of a track may not always be the sole determinant of directness (e.g., redundant paths).  

**Evidence from Trajectory H09:**  
- **K3 (BE)** in the initial map: No direct track, but B and E are connected via C (BC and CE). Thus, **indirect**.  
- **K2 (CD)** in the initial map: No direct track, and no path exists between C and D. Thus, **disconnected**.  
- **K3 (BE)** after adding CD: Track BE is absent, but B and E remain connected via C. Thus, **indirect**.  

**Conclusion:**  
The skill leverages the map's existing tracks to infer connectivity, distinguishing between direct, indirect, and disconnected states based on track presence and path availability.

[reuse skill: toggle-track-between-stations | when: checking track presence | provides: track state]

**Workflow**  
1. Identify the button press and its assigned station pair (e.g., K1 → AB).  
2. Check if the track between the pair exists in the current map using the toggle skill's state verification.  
3. Analyze connectivity between the stations:  
   - If the track exists → **direct**.  
   - If the track does not exist, check for alternative paths through other tracks.  
   - If no alternative paths exist → **disconnected**.  
   - If alternative paths exist → **indirect**.  
4. Return the classification result.  

**Verification**  
- Confirm the classification matches the current track state and connectivity.  
- Ensure no changes to tracks outside the inspection_pair assignment.  

**Constraints / Guardrails**  
- Only the track specified in `inspection_pairs` is considered for classification.  
- The classification is deterministic based on the current map state.  
- The same button always refers to the same inspection_pair.  

**Output**  
- Classification result: "direct", "indirect", or "disconnected".  
- No changes to tracks outside the inspection_pair assignment.
