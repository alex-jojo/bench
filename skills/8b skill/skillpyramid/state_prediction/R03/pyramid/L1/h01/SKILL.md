---
name: state-prediction-r03-h01
description: |
  Skill that applies button edits based on pre-press track relationships, delegating to track-presence-check for classification
---

### Skill: Button Edit Rules and Pre-Press Relationship Classification

**Purpose**  
Applies button edits to track maps while relying on track-presence-check to classify pre-press relationships (direct/indirect/disconnected).

**When to Use**  
- When executing button presses that modify track presence.  
- When determining the initial state of an inspection pair before applying edits.  

**Inputs / Expected Context**  
- Current track map (set of present tracks).  
- Inspection pair (e.g., AB, CD, BE).  
- Button action (e.g., K1, K2, K3).  

**Workflow**  
1. [reuse skill: track-presence-check | when: checking track presence | provides: direct/indirect/disconnected relationship]  
   - Classify the pre-press relationship using the track-presence-check skill.  
2. Apply the button's edit (add/remove track) based on the inspection pair.  
3. Analyze the resulting map state for trajectory consistency.  

**Verification**  
- Confirm the pre-press relationship classification matches the track-presence-check result.  
- Validate that the button's edit correctly modifies the track state.  

**Constraints / Guardrails**  
- Depends on track-presence-check for accurate relationship classification.  
- Assumes the map state is accurate and up-to-date.  
- Does not handle indirect path analysis directly; requires separate verification.  

**Output**  
- **Direct/Indirect/Disconnected** classification based on pre-press track presence.  
- Updated map state after applying the button's edit.
