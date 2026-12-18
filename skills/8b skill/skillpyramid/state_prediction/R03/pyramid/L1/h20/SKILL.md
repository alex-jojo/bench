---
name: state-prediction-r03-h20
description: |
  Classifies pre-press relationships using track presence checks with delegated reuse
---

### Skill: Button Action and Pre-Press Relationship Classification

**Purpose**  
Classify the pre-press relationship of a button's inspection pair using track presence analysis, delegating to the track-presence-check skill.

**When to Use**  
- Before pressing a button to determine the initial state of the inspection pair's track.  
- When analyzing connectivity based on the current map state.  

**Inputs / Expected Context**  
- The current track map (set of present tracks).  
- The inspection pair (e.g., AB, CD, BE).  
- [reuse skill: track-presence-check | when: checking track presence | provides: track presence and connectivity]

**Workflow**  
1. Use [reuse skill: track-presence-check] to determine the relationship type (direct/indirect/disconnected) for the inspection pair.  
2. Validate the classification against the current track configuration and connectivity rules.  

**Verification**  
- Confirm the relationship classification matches the track-presence-check output.  
- Validate consistency with observed edits and map states.  

**Constraints / Guardrails**  
- Relies on accurate track-presence-check results.  
- Assumes the map state is accurate and up-to-date.  

**Output**  
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track absent but connected via other tracks.  
- **Disconnected**: Track absent and no alternative paths exist.
