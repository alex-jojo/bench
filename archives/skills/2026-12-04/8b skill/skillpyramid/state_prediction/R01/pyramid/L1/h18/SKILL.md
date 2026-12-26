---
name: state-prediction-r01-h18
description: |
  Skill: Button Effects and Track Toggling with Classification
---

### Skill: Button Effects and Track Toggling with Classification

**Purpose**  
Determines the effect of a button press by delegating track state assessment and toggle operations to the `track-toggle-classification` skill, ensuring consistent classification and action application.

**When to Use**  
- When assessing the impact of a button press on track connectivity.  
- For all instances in the trajectory where button actions modify track states.  

**Inputs / Expected Context**  
- Current map state (track presence/absence).  
- Inspection pair (e.g., "AB", "CD", "BE").  
- Button action (e.g., "K1", "K2", "K3").  

**Workflow**  
1. **Delegate Classification and Toggle**: Use the `track-toggle-classification` skill to classify the relationship (direct/indirect/disconnected) between the inspection pair and apply the toggle action based on the current map state.  
2. **Validate Outcome**: Confirm the classification matches the pre-toggle map state and the toggle action aligns with the track's presence/absence change.  

**Verification**  
- Confirm classification matches the map state before the toggle.  
- Validate the toggle action aligns with the track's presence/absence change.  

**Constraints / Guardrails**  
- Relies on `track-toggle-classification` for classification and toggle logic.  
- Assumes the same button and relationship always select the same edit.  
- Does not handle indirect paths unless explicitly tracked.  

**Output**  
- Updated track state after the toggle.  

[reuse skill: track-toggle-classification | when: assessing track state | provides: relationship classification and toggle]
