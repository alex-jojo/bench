---
name: state-prediction-r01-h09
description: |
  Skill: Button Press Effects and Relationship Classification with Reuse
---

### Skill: Button Press Effects and Relationship Classification

**Rules:**
- **K1 (AB)**: Toggles the track between **A and B**.
- **K2 (CD)**: Toggles the track between **C and D**.
- **K3 (BE)**: Toggles the track between **B and E**.

**Applicability:**
- Each button press **adds or removes** the track specified by its inspection pair. For example, pressing **K1** adds AB if absent or removes it if present.
- The relationship between stations in the inspection pair is determined **before** the button press using the `track-presence-and-connectivity-checker` skill.

**Workflow:**
1. **Determine Pre-Press Relationship**:  
   Use the `track-presence-and-connectivity-checker` skill to classify the relationship (direct/indirect/disconnected) for the inspection pair.  
   ```text
   [reuse skill: track-presence-and-connectivity-checker | when: pre-press inspection | provides: relationship classification]
   ```
2. **Apply Button Press**:  
   Toggle the specified track (e.g., K1 toggles AB) based on its current presence.  
3. **Post-Press Analysis**:  
   Re-evaluate relationships after the track change, if required by the task.

**Observations from Trajectory H09:**  
- Consistent toggling behavior for K1, K2, and K3 is confirmed through multiple steps.  
- Inconsistencies in steps 1 and 4 are noted but do not invalidate the core rules.  

**Unresolved Cases:**  
- Indirect connections (e.g., A→C→D via AC and CD) may exist, but the skill relies on explicit track data for classification.  

**Conclusion:**  
This skill now delegates relationship classification to the `track-presence-and-connectivity-checker` skill while retaining its core button press logic and trajectory analysis workflows.
