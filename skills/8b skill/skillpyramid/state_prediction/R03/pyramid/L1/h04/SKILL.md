---
name: state-prediction-r03-h04
description: |
  Determines pre-press relationships by reusing track presence checks to classify direct/indirect/disconnected connections.
---

### Skill: Pre-Press Relationship Determination

**Purpose**  
Classify the pre-press relationship of an inspection pair (direct/indirect/disconnected) by leveraging track presence checks.

**When to Use**  
- Before pressing a button to determine the initial state of the inspection pair's track.  
- When analyzing connectivity based on the current map state.  

**Inputs / Expected Context**  
- The current track map (set of present tracks).  
- The inspection pair (e.g., AB, CD, BE).  

**Workflow**  
1. [reuse skill: track-presence-check | when: checking track presence | provides: direct/indirect/disconnected classification]  

**Verification**  
- Confirm the presence/absence of the inspection pair's track in the map.  
- Validate indirect paths using the current track configuration.  

**Constraints / Guardrails**  
- Relies on track-presence-check for direct track detection and indirect path analysis.  
- Assumes the map state is accurate and up-to-date.  

**Output**  
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track absent but connected via other tracks (e.g., AB absent but A→D→B exists).  
- **Disconnected**: Track absent and no alternative paths exist.
