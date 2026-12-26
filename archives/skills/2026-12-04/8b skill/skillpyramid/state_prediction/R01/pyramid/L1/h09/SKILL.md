---
name: state-prediction-r01-h09
description: |
  Records pre-press track classification and applies toggle actions based on track-toggle-classification results
---

### Skill: Track Relationship Classification and Toggle Application

**Purpose**  
Records the classification of station relationships (direct/indirect/disconnected) before applying toggle actions, using the track-toggle-classification skill for classification logic.

**When to Use**  
- When assessing the state of a track before a button press.  
- When applying toggle actions based on pre-press classification.  

**Inputs / Expected Context**  
- Current map state (track presence/absence).  
- Inspection pair (e.g., "AB", "CD", "BE").  

**Workflow**  
1. **Reuse Classification Logic**:  
   ```text
   [reuse skill: track-toggle-classification | when: inspecting track state | provides: direct/indirect/disconnected classification]
   ```  
   This delegates track presence checks and relationship classification to the specialized toggle skill.  
2. **Record Pre-Press State**: Capture the classification result (direct, indirect, disconnected) before applying any changes.  
3. **Apply Toggle**:  
   - If classification is **direct**, remove the track.  
   - If classification is **indirect** or **disconnected**, add the track.  

**Verification**  
- Confirm the classification matches the map state before the toggle.  
- Validate the toggle action aligns with the track's presence/absence change.  

**Constraints / Guardrails**  
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Relies on track-toggle-classification for classification logic.  

**Output**  
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- The updated track state after the toggle.
