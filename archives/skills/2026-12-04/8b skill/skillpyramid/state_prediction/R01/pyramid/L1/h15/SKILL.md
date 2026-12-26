---
name: state-prediction-r01-h15
description: |
  Classifies track relationships using track-toggle-classification for pre-press state assessment
---

### Skill: Track Relationship Classification Based on Inspection Pair and Current Map State

**Purpose**  
Classifies the relationship between stations in an inspection pair before a button press using a reusable track toggle and classification mechanism.

**When to Use**  
- When assessing the state of a track before a button press.  
- When determining the effect of a button press on connectivity.  

**Inputs / Expected Context**  
- The current map state (track presence/absence).  
- The inspection pair assigned to the button (e.g., "AB", "CD", "BE").  

**Workflow**  
1. [reuse skill: track-toggle-classification | when: assessing state before button press | provides: classification and toggle]  
   - Delegates track presence check, relationship classification (direct/indirect/disconnected), and toggle action to the reusable skill.  
   - Captures the classification result and updated track state from the reused skill.  

**Verification**  
- Confirm the classification result matches the map state before the press.  
- Validate the updated track state aligns with the toggle action's outcome.  

**Constraints / Guardrails**  
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.  

**Output**  
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- The updated track state after the toggle.
